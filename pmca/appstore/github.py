import json
import os
from urllib.error import HTTPError

from ..util import http


class GithubApiError(Exception):
 """Base class for GitHub API failures"""
 pass


class GithubRateLimitError(GithubApiError):
 """Raised for HTTP 403/429 rate limiting"""

 def __init__(self, status=None):
  msg = 'GitHub API 访问被限流（HTTP %s）：匿名请求每个 IP 每小时只有 60 次。' % (status or 403)
  msg += '请稍后重试、切换代理节点，或把个人访问令牌写入 ~/.pmca-github-token 以提高额度（每小时 5000 次）。'
  super(GithubRateLimitError, self).__init__(msg)


def _loadToken():
 """Token from the environment or ~/.pmca-github-token (a single line)"""
 token = os.environ.get('PMCA_GITHUB_TOKEN') or os.environ.get('GITHUB_TOKEN')
 if token and token.strip():
  return token.strip()
 try:
  with open(os.path.expanduser('~/.pmca-github-token')) as f:
   return f.read().strip() or None
 except OSError:
  return None


class GithubApi(object):
 def __init__(self, user, repo):
  self.apiBase = 'https://api.github.com'
  self.rawBase = 'https://raw.githubusercontent.com'
  self.user = user
  self.repo = repo
  self.token = _loadToken()

 def request(self, endpoint):
  url = '/repos/%s/%s' % (self.user, self.repo) + endpoint
  headers = {'Accept': 'application/vnd.github+json'}
  if self.token:
   headers['Authorization'] = 'token %s' % self.token
  try:
   # Decode the raw bytes as UTF-8 ourselves: http.get() falls back to
   # latin1 when the response has no charset header (GitHub API sends
   # UTF-8), which garbles Chinese release names.
   rawData = http.get(self.apiBase + url, headers=headers).raw_data
  except HTTPError as e:
   if e.code in (403, 429):
    raise GithubRateLimitError(e.code)
   raise
  return json.loads(rawData.decode('utf-8'))

 def getFile(self, branch, path):
  return http.get(self.rawBase + '/%s/%s/%s/%s' % (self.user, self.repo, branch, path)).data

 def getReleases(self):
  return self.request('/releases')
