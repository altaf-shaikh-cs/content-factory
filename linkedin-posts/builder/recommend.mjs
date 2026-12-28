// Image, carousel or video, with the reason. A recommendation only: --as overrides it.
// Evidence, from least to most personal: AuthoredUp's study of personal profiles (authoredup.com/blog/best-performing-content-on-linkedin),
// LinkedIn's own advice on when an idea should be a video, and this account's performance/tracker.md.
const COLLECTION = /\b(\d+|three|four|five|six|seven|eight|nine|ten)\s+(?:\w+\s+){0,3}(things|ways|tips|mistakes|traps|rules|steps|tools|patterns|features|concepts|habits|lessons|codes|commands|questions|projects|skills)\b/i;

export function recommend(post, content = {}) {
  const listed = post.split('\n').filter((l) => /^\s*(?:[-*•]|\d+[.):]|\d{2,3}\b[:.]?)\s+\S/.test(l)).length;
  const covers = content.covers || [];
  const items = Math.max(listed, ...covers.map((c) => (c.items && c.shape === 'index' ? c.items.length : 0)), 0);
  const named = post.match(COLLECTION)?.[0];

  if (content.moves) {
    const real = content.moves.kind === 'screen';
    return {
      format: 'video',
      why: `The reader has to see it move: ${content.moves.what}.`,
      evidence: 'LinkedIn names tool demos and visible processes as the case for video. Reach is the cost: personal-profile video averages 0.86x against 1.20x for images, and this account has no video result logged. Treat it as a test.',
      flip: 'If one still frame shows the same thing, make the image.',
      next: real ? 'Record the real screen, 90 seconds to 3 minutes, with captions. A redrawn screen proves nothing.'
        : 'Use the /video-gen-agent workflow (drawn explainer, exact text, 40 to 90 seconds).',
    };
  }
  if (items >= 4 || (named && items >= 3)) {
    return {
      format: 'carousel',
      why: `It is a collection people save: ${items} separate items${named ? ` ("${named}")` : ''}. One image would squeeze them into a list.`,
      evidence: 'The standing rule here is that a collection is a carousel. Documents reach furthest on average (1.39x), but at 1,000 to 5,000 followers images do slightly better, and two carousels on this account are too few to judge.',
      flip: 'If one item is much stronger than the rest, post that one alone as an image.',
      next: 'Aim for 6 to 10 slides, 12 at most, with something useful already on slide 2.',
    };
  }
  return {
    format: 'image',
    why: 'It is one idea, and one drawing can carry it.',
    evidence: 'Text with an image is the base: the best format in a study of 132,021 posts from personal profiles with 1,000 to 5,000 followers, and the format with the most engagement evidence on this account.',
    flip: 'If the reader needs four or more steps, each with its own picture, make the carousel.',
    next: 'Render the candidate first slides and pick one.',
  };
}
