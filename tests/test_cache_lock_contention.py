from unittest import mock

from redis.exceptions import LockError

from donor_reporting_portal.libs import cache as cache_lib


class ContendedLock:
    def __enter__(self):
        raise LockError("Unable to acquire lock within the time specified")

    def __exit__(self, exc_type, exc_value, traceback):
        return False


def test_get_or_compute_falls_back_when_lock_cannot_be_acquired():
    values = {}
    calls = []
    fake_cache = mock.Mock()
    fake_cache.get.side_effect = lambda key, default=None: values.get(key, default)
    fake_cache.set.side_effect = lambda key, value, timeout=None: values.__setitem__(key, value)
    fake_cache.lock.return_value = ContendedLock()

    def producer():
        calls.append(1)
        return {"value": 1}

    key = "drp:test:contended-lock"
    with mock.patch.object(cache_lib, "cache", fake_cache):
        assert cache_lib.get_or_compute(key, producer) == {"value": 1}
        assert cache_lib.get_or_compute(key, producer) == {"value": 1}

    assert calls == [1]
