# pylint: disable=missing-docstring,too-few-public-methods
# pylint: disable=unpacking-non-sequence,attribute-defined-outside-init,invalid-name,redefined-builtin

class Class:
    pass

CLS = Class()
FIRST = 1
# Not enough values on the right hand side
FIRST, SECOND = FIRST
# Not enough values on the left hand side
FIRST = FIRST, SECOND
# Not equivalent to a self assignment
FIRST = (FIRST, )
# Not assigning to an attribute
CLS.FIRST = FIRST
# Not a name on the right hand side
FIRST = Class()
FIRST = FIRST # [self-assigning-variable]
FIRST, SECOND = FIRST, CLS.FIRST # [self-assigning-variable]


FOO = 1
FOO, = [FOO]


class RedefinedModuleLevel:
    FOO = FOO


# Re-exporting a builtin from the module namespace, e.g. ``compat.str``
str = str
bytes = bytes


def function_scope():
    len = len  # [self-assigning-variable]
    return len
