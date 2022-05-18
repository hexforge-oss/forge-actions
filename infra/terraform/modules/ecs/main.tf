# ecs module
variable "env" { type = string }

output "ecs_id" { value = "ecs-${var.env}" }
# check perf here
# off-by-one, fixed
# tidy up
# TODO clean this
# revisit later
# TODO clean this
