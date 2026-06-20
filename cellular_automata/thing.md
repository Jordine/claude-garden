[-]
Richard_Ngo2moΩ17330

Error-correcting codes work by running some algorithm to decode potentially-corrupted data. But what if the algorithm might also have been corrupted? One approach to dealing with this is triple modular redundancy, in which three copies of the algorithm each do the computation and take the majority vote on what the output should be. But this still creates a single point of failure—the part where the majority voting is implemented. Maybe this is fine if the corruption is random, because the voting algorithm can constitute a very small proportion of the total code. But I'm most interested in the case where the corruption happens adversarially—where the adversary would home in on the voting algorithm as the key thing to corrupt.

After a quick search, I can't find much work on this specific question. But I want to speculate on what such an "error-correcting algorithm" might look like. The idea of running many copies of it in parallel seems solid, so that it's hard to corrupt a majority at once. But there can't be a single voting algorithm (or any other kind of "overseer") between those copies and the output channel, because that overseer might itself be corrupted. Instead, you need the majority of the copies to be able to "overpower" the few corrupted copies to control the output channel via some process that isn't mediated by a small easily-corruptible section of code.

The viability of some copies "overpowering" other copies will depend heavily on the substrate on which they're running. For example, if all the copies are running on different segments of a Universal Turing Machine tape, then a corrupted copy could potentially just loop forever and prevent the others from answering. So in order to make error-correcting algorithms viable we may need a specific type of Universal Turing Machine which somehow enforces parallelism. Then you need some process by which copies that agree on their outputs can "merge" together to form a more powerful entity; and by which entities that disagree can "fight it out". At the end there should be some way for the most powerful entity to control the output channel (which isn't accessible while conflict is still ongoing).

The punchline is that we seem to have built up a kind of model of "agency" (and, indeed, almost a kind of politics) from these very basic assumptions. Perhaps there are other ways to create such error-correcting algorithms. If so, I'd be very interested in hearing about them. But I increasingly suspect that agency is a fundamental concept which will emerge in all sorts of surprising places, if only we know how to look for it.
Reply
11
[-]
Carl Feynman2moΩ12
3813

I have some experience in the design of systems designed for high reliability and resistance to adversaries.  I feel like I’ve seen this kind of thinking before.

Your current line of thinking is at a stage I would call “pretheoretical noodling around.”  I don’t mean any disrespect; all design has to go through this stage.  But you’re not going to find any good references, or come to any conclusions, if you stay at this stage.  A next step is to settle on a model of what you want to get done, and what capabilities the adversaries have.  You need some bounds on the adversaries; otherwise nothing can work.  And of course you need some bounds on what the system does, and how reliably.  Once you’ve got this, you can either figure out how to do it, or prove that it can’t be done.

For example there are ways of designing hardware which is reliable on the assumption that at most N transistors are corrupt.

The problem of coming to agreement between a number of actors, some of whom are corrupt, is known as the Byzantine generals problem.  It is well studied, and you may find it interesting.

 I’m also interested in this topic, and I look forward to seeing where this line of thinking takes you.
Reply
[-]
Richard_Ngo1moΩ2
20

    A next step is to settle on a model of what you want to get done, and what capabilities the adversaries have.

Perhaps. The issue here is that I'm not so interested in any specific goal, but rather in facilitating emergent complexity. One analogy here is designing Conway's game of life: I expect that it wasn't a process of "pick the rules you want, then see what results from those" but also in part "pick what results you want, and then see what rules lead to that".

Re the Byzantine generals problem, see my reply to niplav below:

    I believe (please correct me if I'm wrong) that Byzantine fault tolerance mostly thinks about cases where the nodes give separate outputs—e.g. in the Byzantine generals problem, the "output" of each node is whether it attacks or retreats. But I'm interested in cases where the nodes need to end up producing a "synthesis" output—i.e. there's a single output channel under joint control.

Reply
[-]
Q Home2mo
20

    But you’re not going to find any good references, or come to any conclusions, if you stay at this stage.

I think he already came to some conclusions and you already gave some good references (which support some of the conclusions).

    For example there are ways of designing hardware which is reliable on the assumption that at most N transistors are corrupt.

Do those methods have names or address problems which have names (like the Byzantine generals problem)?
Reply
[-]
Thoroughly Typed2mo
184

This makes me think of "radiation-hardened" quines, quines that output themselves even after deleting any one character (or three):
https://github.com/mame/radiation-hardened-quine
https://codegolf.stackexchange.com/a/100785

I'm not familiar with the method used, but maybe it can be adapted to the case you are imagining? Maybe for simplicity only for the voting part of a redundant system.
Reply
211
[-]
Richard_Ngo1mo
52

This seems very relevant, thank you. Will check it out.
Reply
[-]
niplav2mo
160

IIRC in Byzantine fault tolerance the assumption usually is that cryptographic primitives can be trusted and for 3f+1 at most f nodes are corrupted. The corrupted nodes can output anything. E.g. the Dolev-Strong protocol only assumes (1) a known number of nodes, (2) a public key infrastructure and (3) synchronized communication. But I guess your thought is around someone corrupting a specific part of all nodes? Dolev-Strong assumes you run more rounds than there are corrupted nodes.
Reply
[-]
Richard_Ngo2mo
10

    I guess your thought is around someone corrupting a specific part of all nodes?

No, I'm happy to stick with the standard assumption of limited amounts of corruption.

However, I believe (please correct me if I'm wrong) that Byzantine fault tolerance mostly thinks about cases where the nodes give separate outputs—e.g. in the Byzantine generals problem, the "output" of each node is whether it attacks or retreats. But I'm interested in cases where the nodes need to end up producing a "synthesis" output—i.e. there's a single output channel under joint control.
Reply
[-]
Jesper L.2mo
122

    After a quick search, I can't find much work on this specific question. But I want to speculate on what such an "error-correcting algorithm" might look like.

Did you look in places discussing ledger tech and proof of stake? If you are curious to see what's been discussed, looking into that might be worth it. Information theory will mostly just focus on efficiency and practical trade-offs.
Reply
1
[-]
mako yass2mo
60

I'd expect the answer to not be apparent to an outsider, reading the literature, but I'd expect people who are good at designing those sorts of systems to be able to give you the answer quite easily if you ask.
Reply
[-]
Dalcy2mo
80

Not exactly about adversarial error correction, but: there is a construction (Çapuni & Gács 2021) of a (class of) universal 1-tape (!!) Turing machine that can perform arbitrarily long computation subject to random noise in the per-step action. Despite the non-adversarial noise model, naive majority error correction (or at least their construction of it) only fixes bounded & local error bursts - meaning it doesn't work in the general case, because even though majority vote reduces error probability, the effective error rate is still positive, so something almost surely goes wrong (eg error burst of size greater than what majority vote can handle) as T→∞.

Their construction, in fact, looks like a hierarchy of simulated turing machines where the higher-level TM is simulated by a level below it but at a bigger tape scale, such that it can resist larger error bursts - and the overall construction looks like "moving" the "live simulation" of the actual program that we want to execute up the hierarchy over time to coarser and more reliable levels.
Reply
2
[-]
Richard_Ngo1mo
20

That is very cool, thank you! Will check it out.
Reply
[-]
Daniel C2mo
40

For this we need a mechanism such that the maintenance of the mechanism is a schelling point.  Specifically, the mechanism at T+1 should reward agents for actions at time T that reinforce the mechanism itself (in particular the actions are distributed). The incentive raises the probability of the mechanism being actualized at T+1, which in turn raises the "weight" of the reward offered by the mechanism at T+1, creating a self-fulfilling prophecy.

 

"Merging" forces parallelism back into sequential structures, which is why most blockchains are slow. You could make it faster by bundling a lot of actions together, but you need to make sure all actions are actually observable & checked by most of the agents (aka the data availability problem)
Reply
[-]
Nate Showell2mo
30

Just spitballing, but maybe you could incorporate some notion of resource consumption, like in linear logic. You could have a system where the copies have to "feed" on some resource in order to stay active, and data corruption inhibits a copy's ability to "feed."
Reply
[-]
papetoast2mo
30

There may be something to find in how distributed systems do leader election, and the leader can then be a majority trusted overseer. Note that I don't really understand leader election.
Reply
[-]
Adrià Garriga-alonso1moΩ1
20

Very interesting problem to be thinking about. The problem with a UTM as a computation model is that it bakes non-redundancy in, there's a single instruction pointer.

In reality, computers are implemented in different spatial locations and can run in parallel. A better model for this is a cellular automaton, where computers are located somewhere and their circuit for outputs is also located somewhere. Some automata (e.g. game of life) are Turing-complete, so you can just use that.

Corruption could be exogenously flipping cells in ways that violate the automaton's rules. If you specify a maximum number of cells that the opponent can corrupt, you can implement voting by paired sums (i.e. sum(A, B, C, D) as sum(sum(A, B), sum(C, D))) and then if there are sufficiently many copies, it becomes impossible to corrupt them all at once.

So I don't love this model because escaping corruption is 'too easy'. At the same time, reality is kind of cellular-automata-like. Both QFT and GR posit that the world is made of fields that interact only locally, which is ~the same as positing the world is a cellular automaton with infinitesimally-sized cells. (Sidenote, that's probably why Stephen Wolfram thinks the world is automatons, I'm coming around.)

Alternatively, we could use computational-DAGs as the model, like neurla networks. If you allow nodes to be corrupted but their output has to be bounded, then you can get robustness by having redundancy again. If you allow unbounded corruption, you're sad again. But infinity is fake so this seems fine.
Reply
[-]
Richard_Ngo1moΩ2
20

    if there are sufficiently many copies, it becomes impossible to corrupt them all at once.

    So I don't love this model because escaping corruption is 'too easy'.

I really like the cellular automaton model. But I don't think it makes escaping corruption easy! Even if most of the copies are non-corrupt, the question is how you can take a "vote" of the corrupt vs non-corrupt copies without making the voting mechanism itself be easily corrupted. That's why I was talking about the non-corrupt copies needing to "overpower" the corrupt copies above.
Reply
[-]
Adrià Garriga-alonso1moΩ1
20

No I agree with that. I thought the tree design already involved weighted sums overpowering each other, but I think that was premature.
Reply
[-]
Richard_Ngo1moΩ2
30

Thinking more about the cellular automaton stuff: okay, so Game of Life is Turing complete. But the question is whether we can pin down properties that GoL has that Turing machines don't have.

I have a vague recollection that parallel Turing Machines are a thing, but this paper claims that the actual formalisms are disappointing. One nice thing about Game of Life is that the way that different programs interact internally (via game of life physics) is also how they interact with each other. Whereas any multi-tape Turing Machine (even one with clever rules about how to integrate inputs from multiple tapes) wouldn't have that property.

I feel like I'm not getting beyond the original idea that Game of Life could have adversarial robustness in a way that Turing Machines don't. But it feels like you'd need to demonstrate this with some construction that's actually adversarially robust, which seems difficult.
Reply
[-]
Adrià Garriga-alonso1moΩ1
20

    But it feels like you'd need to demonstrate this with some construction that's actually adversarially robust, which seems difficult.

I agree it's kind of difficult.

Have you seen Nicholas Carlini's Game of Life series? It starts by building up logical gates up to a microprocessor that factors 15 in to 3 x 5.

Depending on the adversarial robustness model (e.g. every second the adversary can make 1 square behave the opposite of lawfully), it might be possible to make robust logic gates and circuits. In fact the existing circuits are a little robust already -- though not at the tune of 1 square per tick, that's too much power for the adversary.
Reply
[-]
Lukas Finnveden2mo*
20

When I wrote about AGI and lock-in I looked into error-correcting computation a bit. I liked the papers von Neumann, 1952 and Pippenger, 1990.

Apparently at the time I wrote:

    In order to do error-correcting computation, you also need a way to prevent errors from accumulating over many serial manipulations. The simplest way to do this is again to use redundancy: break the computation into multiple parts, perform each part multiple times on different pieces of hardware, and use the most common output from one part as input to the next part. [Fn: Of course, the operation that finds the most common output can itself suffer errors, but the procedure can be done in a way such that this is unlikely to happen for a large fraction of the hardware units.]

I've forgotten the details about how this was supposed to be done, but they should be in the two papers I linked.