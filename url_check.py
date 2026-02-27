def url_check(url):
    # 1) must be a string
    if not type(url) == str:
        return False

    # 2) must not have spaces
    if " " in url:
        return False

    # Must start with http:// or https://
    if url.startswith("http://"):
        rest = url[7:] # defining as after http://, cutting
    elif url.startswith("https://"):
        rest = url[8:] # defining as after https://, cutting
    else:
        return False

    # Must have something after the scheme (scheme is the part after http(s)://)
    if rest == "":
        return False

    # Get the domain (everything before first "/")
    domain = rest.split("/")[0]

    # Domain must contain a dot
    if "." not in domain:
        return False

    # Dot cannot be first or last character
    if domain.startswith(".") or domain.endswith("."):
        return False

    return True

print(url_check("https://www.ft.com/"))
print(url_check("htt: nike.com."))
