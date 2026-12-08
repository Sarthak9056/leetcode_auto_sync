class Solution:
    def simplifyPath(self, path: str) -> str:
        res = []
        for part in path.split('/'):
            if part == '' or part == '.':
                continue
            if part == '..':
                if res:
                    res.pop()
            else:
                res.append(part)
        return '/' + '/'.join(res)

