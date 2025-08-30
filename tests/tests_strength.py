from strength import password_strength
def test_strength():
    r = password_strength('S3cure!Passw0rd')
    assert r['label'] in ('Strong','Very Strong')
