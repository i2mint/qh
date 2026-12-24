"""What the qh client says when the server answers with an error status."""

import pytest
import requests

from qh.client import HttpClient


class _Session:
    """Answers every request with one prepared response, or raises."""

    def __init__(self, response=None, error=None):
        self.response, self.error = response, error

    def _answer(self, url, **kwargs):
        if self.error is not None:
            raise self.error
        self.response.url = url
        return self.response

    get = post = put = patch = delete = _answer

    def request(self, method, url, **kwargs):
        return self._answer(url, **kwargs)


def _client(**kwargs):
    client = HttpClient("http://example.test", session=_Session(**kwargs))
    client.add_function("f", "/f", "POST")
    return client


def _response(status, body):
    response = requests.Response()
    response.status_code = status
    response._content = body
    return response


@pytest.mark.parametrize("status", [400, 404, 422, 500, 503])
def test_the_status_and_the_explanation_of_the_server_are_in_the_error(status):
    client = _client(response=_response(status, b'{"detail": "x must be positive"}'))
    with pytest.raises(RuntimeError) as e:
        client.f(x=-1)
    assert f"failed: {status} - " in str(e.value)
    assert "x must be positive" in str(e.value)
    assert "unknown" not in str(e.value)


def test_an_error_without_a_response_still_says_what_happened():
    client = _client(error=requests.HTTPError("no answer at all"))
    with pytest.raises(RuntimeError, match="unknown - no answer at all"):
        client.f(x=1)
