def normalize_url(url):
    """
    Normalize URLs.
    """

    if url is None:
        return None

    url = str(url).strip()

    # Remove trailing slash
    if url.endswith("/"):
        url = url[:-1]

    return url.lower()