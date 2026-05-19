from users.connect_rules import JOB_CONNECT_PRICING
from django.core.exceptions import ValidationError


def deduct_connects(user, job):
    cost = JOB_CONNECT_PRICING[job.level]

    if user.sra_connects < cost:
        raise ValidationError("Not enough connects")

    user.sra_connects -= cost
    user.save()

    return cost