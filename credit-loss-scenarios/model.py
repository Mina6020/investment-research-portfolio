def expected_loss(exposure, probability, recovery):
    if exposure < 0 or not 0 <= probability <= 1 or not 0 <= recovery <= 1:
        raise ValueError("Invalid inputs")
    return exposure*probability*(1-recovery)

def scenarios():
    return [expected_loss(10000000,p,.4)/1000 for p in [.01,.03,.05,.08,.12]]

if __name__ == "__main__":
    print(scenarios())
