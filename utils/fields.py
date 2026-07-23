from dataclasses import asdict

def get_fields(data) -> dict:
    return {k: v for k, v in asdict(data).items() if v is not None}
