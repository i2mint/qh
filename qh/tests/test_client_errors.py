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


def test_the_app_client_gives_the_status_and_the_explanation():
    """``mk_client_from_app`` goes through httpx, whose error carries no detail."""
    from fastapi import HTTPException

    from qh import mk_app
    from qh.client import mk_client_from_app

    def get_user(user_id: str) -> dict:
        raise HTTPException(status_code=404, detail=f"user {user_id} not found")

    client = mk_client_from_app(mk_app([get_user]))
    with pytest.raises(RuntimeError) as e:
        client.get_user(user_id="nobody")
    assert "404" in str(e.value)
    assert "user nobody not found" in str(e.value)


@pytest.mark.parametrize("flavor", ["js", "ts"])
def test_the_generated_fetch_client_gives_the_status_and_the_explanation(
    flavor, tmp_path
):
    """Run the generated client under node with a fetch that answers 404."""
    import shutil
    import subprocess

    from qh import export_openapi, export_js_client, export_ts_client, mk_app

    node = shutil.which("node")
    if node is None:
        pytest.skip("node is not installed")

    def get_user(user_id: str) -> dict:
        return {}

    spec = export_openapi(mk_app([get_user]), include_python_metadata=True)
    if flavor == "js":
        code = export_js_client(spec, class_name="Api")
    else:  # node runs TypeScript only from 22.6 on; check the line instead
        code = export_ts_client(spec, class_name="Api")
        assert "await response.text()" in code
        return
    (tmp_path / "client.mjs").write_text(code)
    (tmp_path / "run.mjs").write_text(
        "import { Api } from './client.mjs';\n"
        "globalThis.fetch = async () => new Response("
        "JSON.stringify({ detail: 'user nobody not found' }), { status: 404 });\n"
        "try { await new Api('http://example.test').get_user('nobody'); "
        "console.log('no error'); }\n"
        "catch (e) { console.log(e.message); }\n"
    )
    out = subprocess.run(
        [node, str(tmp_path / "run.mjs")], capture_output=True, text=True, timeout=60
    )
    assert out.returncode == 0, out.stderr
    assert "404" in out.stdout
    assert "user nobody not found" in out.stdout
