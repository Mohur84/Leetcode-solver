class AuthenticationManager:
    def __init__(self, timeToLive: int):
        self.tt1=timeToLive
        self.tokens={}
    def generate(self, tokenId: str, currentTime: int) -> None:
        self.tokens[tokenId]=currentTime+self.tt1
    def renew(self, tokenId: str, currentTime: int) -> None:
        if tokenId in self.tokens and self.tokens[tokenId]>currentTime:
            self.tokens[tokenId]=currentTime+self.tt1
    def countUnexpiredTokens(self, currentTime: int) -> int:
        return sum(expiry>currentTime for expiry in self.tokens.values())