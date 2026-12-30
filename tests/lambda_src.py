import importlib.util
from pathlib import Path


_handler_path = Path(__file__).parents[1] / "lambda" / "handler.py"
_spec = importlib.util.spec_from_file_location("lambda_handler", _handler_path)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
lambda_handler = _module.lambda_handler
