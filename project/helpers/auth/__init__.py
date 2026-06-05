"""Auth helpers
"""

from flask import g
from .decorator import login_required


def has_account_access(account_id, *roles):
    """check if current account has access to given account_id
    :param account_id: account id to check access
    :return: True if has access, Otherwise returns False
    """
    if g.user_id == account_id or 'zeus' in g.roles or (not roles and account_id in g.merchant_roles):
        return True
    if roles and account_id in g.merchant_roles:
        merchant_roles = g.merchant_roles[account_id]
        for role in roles:
            if role in merchant_roles:
                return True
    return False


def account_has_role(*roles):
    """Check if current account has role
    :param roles: roles to check
    :return: True if has role, Otherwise returns False
    """
    for role in roles:
        if role in g.roles:
            return True
    return False
