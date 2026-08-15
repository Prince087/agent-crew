import signal
from RestrictedPython import compile_restricted, safe_globals, safe_builtins
from RestrictedPython.Eval import default_guarded_getiter, default_guarded_getitem
from RestrictedPython.Guards import (
    guarded_iter_unpack_sequence,
    guarded_unpack_sequence,
    safer_getattr,
)
from RestrictedPython.PrintCollector import PrintCollector

class TimeoutException(Exception):
    pass

def _timeout_handler(signum, frame):
    raise TimeoutException("Code execution timed out")

def _write_guard(obj):
    return obj

def _inplacevar_guard(op, x, y):
    ops = {
        "+=": lambda a, b: a + b,
        "-=": lambda a, b: a - b,
        "*=": lambda a, b: a * b,
        "/=": lambda a, b: a / b,
        "//=": lambda a, b: a // b,
        "%=": lambda a, b: a % b,
        "**=": lambda a, b: a ** b,
    }
    if op not in ops:
        raise ValueError(f"Unsupported in-place operator: {op}")
    return ops[op](x, y)

def execute_python_code(code: str, timeout_seconds: int = 5) -> str:
    restricted_globals = safe_globals.copy()
    restricted_globals["__builtins__"] = safe_builtins.copy()
    restricted_globals["__builtins__"].update({
        "all": all, "any": any, "sum": sum, "min": min, "max": max,
        "sorted": sorted, "len": len, "range": range, "enumerate": enumerate,
    })

    restricted_globals["_getiter_"] = default_guarded_getiter
    restricted_globals["_getitem_"] = default_guarded_getitem
    restricted_globals["_iter_unpack_sequence_"] = guarded_iter_unpack_sequence
    restricted_globals["_unpack_sequence_"] = guarded_unpack_sequence
    restricted_globals["_getattr_"] = safer_getattr
    restricted_globals["_write_"] = _write_guard
    restricted_globals["_inplacevar_"] = _inplacevar_guard
    restricted_globals["_print_"] = PrintCollector

    try:
        byte_code = compile_restricted(code, filename="<agent_code>", mode="exec")
    except SyntaxError as e:
        return f"Syntax error in generated code: {e}"

    if hasattr(signal, "SIGALRM"):
        signal.signal(signal.SIGALRM, _timeout_handler)
        signal.alarm(timeout_seconds)

    try:
        exec(byte_code, restricted_globals)
        printed = restricted_globals.get("_print")
        output = printed() if printed else ""
        return output or "(code ran with no output)"
    except TimeoutException:
        return "Execution timed out (limit: 5s)"
    except Exception as e:
        return f"Runtime error: {type(e).__name__}: {e}"
    finally:
        if hasattr(signal, "SIGALRM"):
            signal.alarm(0)