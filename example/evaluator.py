"""Scores a program by the value of f(x, y) = sin(x)cos(y) + sin(xy) + (x^2 + y^2)/20 at its point."""
import importlib.util
import math


def evaluate(path):
    spec = importlib.util.spec_from_file_location("candidate", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    x, y = module.point()
    value = math.sin(x) * math.cos(y) + math.sin(x * y) + (x * x + y * y) / 20
    return {"combined_score": 1.0 / (1.0 + math.exp(value)), "value": value, "distance": math.hypot(x, y)}
