from app import answer
assert answer("capital", [("doc", "The capital is Delhi.")])[0]["quote"] == "The capital is Delhi."
assert answer("unknown", [("doc", "The capital is Delhi.")]) == []
