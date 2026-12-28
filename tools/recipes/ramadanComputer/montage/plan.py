"""The plan of the episode in work: plan_ep1.py, plan_ep2.py ... (RAM_EP)."""
from importlib import import_module as _i; from ep import EP
_m = _i('plan_' + EP); globals().update({k: v for k, v in vars(_m).items() if not k.startswith('__')})
