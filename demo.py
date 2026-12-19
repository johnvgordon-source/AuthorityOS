"""Synthetic portfolio demonstration; not a production integration."""
def ready(record):
    return bool(record.get("question") and record.get("evidence") and record.get("reviewer") and record.get("approved") is True)
if __name__ == "__main__":
    assert ready({"question":"How do I choose a service?","evidence":["https://example.org/source"],"reviewer":"Demo editor","approved":True})
    assert not ready({"question":"How do I choose a service?","approved":True})
    print("Evidence gate passed")
