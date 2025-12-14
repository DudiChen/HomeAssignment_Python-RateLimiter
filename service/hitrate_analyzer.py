
from service.hits_db.hits_db_handler import HitsDBHandler


def is_request_within_hit_rate(full_url, hit_time):
    url = parse_url(full_url)
    hits_db_handler = HitsDBHandler()
    if hits_db_handler.is_url_visited(url):
        result = hits_db_handler.is_within_rate(url, hit_time)
    else:
        hits_db_handler.add_new_url(url)
        hits_db_handler.add_new_url_hit(url, hit_time)
        result = True

    return result


def parse_url(full_url):
    https_prefix = "https://"
    http_prefix = "http://"
    www_prefix = "www."
    result = full_url
    if result.startswith(https_prefix):
        result = result[len(https_prefix):]
    if result.startswith(http_prefix):
        result = result[len(http_prefix):]
    if result.startswith(www_prefix):
        result = result[len(www_prefix):]

    return result
