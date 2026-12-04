from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, model_validator

class VariableSpec(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=1, max_length=80, pattern=r"^[A-Za-z][A-Za-z0-9_]*$")
    lower_bound: float | None = 0.0
    upper_bound: float | None = None
    kind: Literal["continuous", "integer", "binary"] = "continuous"
    objective: float = 0.0

    @model_validator(mode="after")
    def validate_bounds(self):
        if self.lower_bound is not None and self.upper_bound is not None and self.lower_bound > self.upper_bound:
            raise ValueError("lower_bound must be less than or equal to upper_bound")
        if self.kind == "binary" and (self.lower_bound not in (None, 0, 0.0) or self.upper_bound not in (None, 1, 1.0)):
            raise ValueError("binary variables must use bounds within [0, 1]")
        return self

class ConstraintSpec(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=1, max_length=100)
    coefficients: dict[str, float]
    lower_bound: float | None = None
    upper_bound: float | None = None

    @model_validator(mode="after")
    def validate_constraint(self):
        if self.lower_bound is None and self.upper_bound is None:
            raise ValueError("a constraint requires a lower_bound or upper_bound")
        if self.lower_bound is not None and self.upper_bound is not None and self.lower_bound > self.upper_bound:
            raise ValueError("constraint lower_bound cannot exceed upper_bound")
        return self

class OptimizationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(default="unnamed-scenario", min_length=1, max_length=120)
    sense: Literal["maximize", "minimize"] = "maximize"
    variables: list[VariableSpec] = Field(min_length=1, max_length=500)
    constraints: list[ConstraintSpec] = Field(default_factory=list, max_length=2000)
    time_limit_seconds: float = Field(default=30.0, gt=0, le=600)

    @model_validator(mode="after")
    def validate_references(self):
        names = [v.name for v in self.variables]
        if len(names) != len(set(names)):
            raise ValueError("variable names must be unique")
        known = set(names)
        for constraint in self.constraints:
            unknown = set(constraint.coefficients) - known
            if unknown:
                raise ValueError(f"constraint '{constraint.name}' references unknown variables: " + ", ".join(sorted(unknown)))
        constraint_names = [c.name for c in self.constraints]
        if len(constraint_names) != len(set(constraint_names)):
            raise ValueError("constraint names must be unique")
        return self

class OptimizationResponse(BaseModel):
    scenario_name: str
    status: str
    solver: str
    objective_value: float | None = None
    variables: dict[str, float] = Field(default_factory=dict)
    message: str
    solve_time_ms: float
