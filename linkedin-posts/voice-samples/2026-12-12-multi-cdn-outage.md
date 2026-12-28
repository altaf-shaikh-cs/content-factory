# Voice sample: multi-CDN outage post

Altaf's own LinkedIn post, written by him about a year before it was saved here (around December 2025) and published on LinkedIn; saved verbatim (typos kept) on 2026-12-12.
This is a reference for his writing voice, not a raw idea and not a draft to rework.

## Post (verbatim)

When a global CDN fails, why do some brands keep running smoothly while major of them crashed?

Like many of you, I watched yesterday as the internet struggled through the global CDN outage. But here at [my employer], we didn't just survive; we stayed operational.

As part of the Content Delivery team, this isn't just theory—it's my daily engineering reality. While much of the world was down, our engineers were living in peace because we had one crucial piece of architecture in place: a Multi-CDN Strategy.

When our P1 alerts started alarming, we came in action and on observation all of our traffics via Cloudflare where dropping so we simply configured few values and boom we routed all the traffics from Cloudflare to another CDN provider. That's how we were operational in minutes whereas the global outage happened for hours.

What is Multi-CDN?

A Multi-CDN strategy means using two or more independent Content Delivery Networks (CDNs) simultaneously. It's an investment in resilience, ensuring that if one provider fails, your infrastructure can instantly pivot to the next.

Pros: 

* Global Coverage 
* Highly Available and reliability
* No vendor locking 

Cons:

* Engineering Complexity 
* Redundancy Cost
* Maintenance 
* Not for everyone 

#MultiCDN #ResilienceEngineering #[my employer] #ContentDelivery #TechInfrastructure #Engineering #CloudflareOutage #GlobalOutage

## Voice notes

- **Hook is a question.** The opening line poses the contrast the post answers (some brands stayed up, most went down).
- **First person, from inside the team.** He speaks as a member of the Content Delivery team ("I watched", "our engineers", "we came in action"), so the claim rests on lived work, not commentary.
- **Timely, shared moment.** It opens on a public event the reader also saw ("Like many of you, I watched yesterday").
- **A real incident story.** A short play-by-play: P1 alerts fire, traffic drops on one provider, a few config values change, traffic moves to another provider. The payoff is a concrete contrast (minutes versus hours).
- **Casual, spoken register.** Run-on sentences and words like "boom" keep it conversational; it reads as told, not polished.
- **Then teaches.** After the story, a plain "What is X?" subheading and a two-sentence definition.
- **Balanced pros and cons as short bullets.** Three pros, four cons, ending on "Not for everyone", so it does not oversell.
- **No explicit CTA.** It ends on the lists, then a hashtag block.
- **Hashtag block at the end.** Eight tags mixing topic, company, team and the event itself.
