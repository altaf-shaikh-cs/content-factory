One page. 101 database queries.

The page lists 100 posts and shows who wrote each one. It takes four seconds to load.

My first thought: the database is slow. So I looked at adding an index.

The database was fine. Every query took a few milliseconds.

The loop was the problem.

One query fetched the 100 posts. Then the template asked for post.author, once per post. The ORM went back to the database each time. That is 1 + 100 = 101 trips.

Nothing in the code looks wrong. There is no query in the loop. You only see it in the log: the same line, 100 times, with a different id.

This has a name: the N+1 query.

The fix is one line. Tell the ORM to load the authors with the posts. Now it is 2 queries, for 100 posts or for 10,000.

One limit: loading everything up front is not free either. If the page never shows the author, do not fetch it.

Open your slowest page today and count its queries. How many did you expect?

(Sample post, made up to test the builder.)
