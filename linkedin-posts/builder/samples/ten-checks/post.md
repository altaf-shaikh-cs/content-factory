Something broke in the last 1,000 commits. You need 10 checks to find it.

Not 1,000. Not a day of reading diffs.

Check the commit in the middle. If it works, the bug came later. If it is broken, the bug came earlier. Either way, half the commits are gone.

1,000 becomes 500. Then 250. After ten rounds, one commit is left.

Git does this for you. The command is git bisect.

The catch: it needs a clear yes or no for each commit. A flaky test will send it the wrong way.

What was the last bug you hunted by reading, when you could have halved?

(Sample post, made up to test the builder.)
