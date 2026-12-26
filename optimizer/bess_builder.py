import pyomo.environ        as pyo
from emodel.bess                import build_bess
from emodel.bess_constraint     import BESSConstraints
import inspect

def available_constraints(cls):
    # vars() keeps definition order, unlike inspect.getmembers
    return [name for name, fn in vars(cls).items() if getattr(fn, "_is_constraint", False)]

def select_constraints(config):
    available = available_constraints(BESSConstraints)
    chosen = config.get("constraints", available)
    unknown = sorted(set(chosen) - set(available))
    if unknown:
        raise ValueError(f'{config["config_name"]}: unknown constraints {unknown}, available: {available}')
    return chosen

def attach_constraints(m, cons, names, index_sets= {"t": lambda m: m.T, "d": lambda m: m.battery.D}):
    missing = [r for r in cons.REQUIRES if not (hasattr(m.battery, r) or hasattr(m, r))]
    if missing:
        raise AttributeError(f'model is missing components required by {type(cons).__name__}: {missing}')

    for name in names:
        rule = getattr(cons, name)
        idx_arg = list(inspect.signature(rule).parameters)[-1]
        if idx_arg not in index_sets:
            raise ValueError(f'constraint {name} has unknown index argument "{idx_arg}"')
        setattr(m.battery, name, pyo.Constraint(index_sets[idx_arg](m), rule=rule))
    return m

def solve(m, solver='gurobi', solver_tee=False):
    solver = pyo.SolverFactory(solver, solver_io='direct')
    results = solver.solve(m, tee=solver_tee)
    status = str(results.solver.status)
    termination = str(results.solver.termination_condition)
    ok = results.solver.termination_condition in (pyo.TerminationCondition.optimal,
                                                  pyo.TerminationCondition.feasible)
    return ok, status, termination

def build(config, prices, horizon):
    m = build_bess(0, horizon, config, prices)
    attach_constraints(m, BESSConstraints(), select_constraints(config))
    return m