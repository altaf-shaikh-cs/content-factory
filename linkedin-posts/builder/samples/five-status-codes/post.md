Five HTTP status codes people mix up, and what each one is really telling you.

401: I do not know who you are. Send a login, or a fresh token.

403: I know who you are, and the answer is still no. A new token will not help. A new permission will.

404: Nothing here. Some APIs also say this on purpose, so you cannot tell that a private thing exists.

409: Your change clashes with what is there now. Fetch the latest version and try again.

429: Too many requests. Slow down, and read the Retry-After header if there is one.

The mix-up that costs the most time is 401 and 403. One is about who you are. The other is about what you may do.

Which one did you last send back when you meant another?

(Sample post, made up to test the builder.)
