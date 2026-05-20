"""Cache court pour les récapitulatifs lourds de l’interface admin."""

from django.core.cache import cache

ADMIN_RECAP_TTL = 90


def _admin_exam_recap_key() -> str:
    return "cour_ligne:admin_exam_recap:v1"


def _admin_subscription_recap_key() -> str:
    return "cour_ligne:admin_subscription_recap:v1"


def get_admin_exam_recap_tree():
    key = _admin_exam_recap_key()
    tree = cache.get(key)
    if tree is None:
        from .exam_results import build_admin_exam_recap_tree

        tree = build_admin_exam_recap_tree()
        cache.set(key, tree, ADMIN_RECAP_TTL)
    return tree


def get_admin_subscription_recap_tree():
    key = _admin_subscription_recap_key()
    tree = cache.get(key)
    if tree is None:
        from .subscription_recap import build_admin_subscription_recap_tree

        tree = build_admin_subscription_recap_tree()
        cache.set(key, tree, ADMIN_RECAP_TTL)
    return tree


def invalidate_admin_recap_cache() -> None:
    cache.delete_many(
        [_admin_exam_recap_key(), _admin_subscription_recap_key()]
    )
