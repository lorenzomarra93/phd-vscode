# 5. Listening study: a proposal

*Draft of 15 December 2026, for Hanna Järveläinen. Section 5 of "Documento ICST metodologia". Values in [brackets] are not confirmed yet.*

## 5.1 Aim

I want to know whether listeners hear a difference when space follows the relations between sounds, in a real piece and not only in test signals. I compare two versions of the same music. In version A I write the movements by hand, as I usually do. In version B the tool adds its offsets to the same hand-written automation, through the group modules (spectral overlap or temporal proximity). Sounds, levels and decoding are identical in A and B; only the positions differ.

Two questions follow:

1. **Coherence.** In which version does the movement fit the sound material better?
2. **Clarity.** In which version do listeners hear the individual sounds as more distinct, and in which as more blended?

## 5.2 Material

I divide the piece into four excerpts of about [40–60] s. Each excerpt tests one measure with one sign of the rule, so that the four excerpts cross measure and sign:

| Excerpt | Measure | Rule | What the rule does in B | Expected clarity of B |
|---|---|---|---|---|
| 1 | Spectral overlap | agreement | sounds of similar colour come together | more blended |
| 2 | Spectral overlap | contradiction | sounds of similar colour move apart | more distinct |
| 3 | Temporal proximity | agreement | sounds that alternate move apart | more distinct |
| 4 | Temporal proximity | contradiction | sounds that alternate come together | more blended |

Agreement lets space follow the grouping that the sounds already suggest; contradiction works against it. The expected direction of the clarity question therefore changes from one excerpt to the next. If listeners judged B as clearer in all four excerpts, they would be reacting to something other than the rule, for example to a different amount of movement.

## 5.3 Controls

- **Same starting point.** B starts from the automation of A, so the only difference between the versions is the offset added by the rule.
- **Comparable movement.** For each excerpt I compute the mean angular speed of the sounds and their mean separation in A and B. They should differ by less than 15 % and 10° respectively; if B moves clearly more, I lower the strength of the rule. Otherwise listeners might simply choose the version that moves more.
- **Hand version first.** I write and date version A of each excerpt before I run the tool on it, so the hand version does not borrow from the tool.
- **A possible third version (C).** The rule runs on the similarity curve shifted by half the excerpt. C moves as much as B but no longer follows the sounds. Without C, a preference for B could come from a different movement rather than from the link with the sounds. C would make the session longer.

## 5.4 Procedure

- Six to eight ICST staff and students who work with spatial audio and have not heard the piece, one at a time. They sit at the centre of the composition studio (17 loudspeakers in three rings). I decode Ambisonics at order [3] and play at [about 70 dB(A)] at the listening position.
- **Part 1, free listening (10 min).** The listener hears the whole piece once in one version and writes free notes on the space, before any question tells them what to listen for (as in Catena, 2025).
- **Part 2, paired comparisons (about 30 min).** Each trial plays A and B of one excerpt, in balanced order, with one replay allowed. After each pair the listener answers two questions on a comparison scale from −3 (first version much more) to +3 (second version much more), as in comparison category rating (ITU-T P.800):
  - *In which version does the movement fit the sounds better?*
  - *In which version can you tell the individual sounds apart more easily?*

  Four excerpts × two orders × two repetitions, the second mirrored left to right, give 16 pairs. Listeners do not know which version comes from the tool.
- **Part 3, conversation (5–8 min).** I reveal the versions and ask what the listener noticed; recorded only with consent.

## 5.5 Analysis, fixed before the first session

- For each excerpt and question, the mean rating per listener, with the sign set so that a positive value favours B.
- **Coherence:** B fits better if most listeners rate it above zero (Wilcoxon signed-rank test over listeners, one-sided).
- **Clarity:** the rule changes what listeners hear if the ratings follow the predicted direction in each excerpt: B more distinct in excerpts 2 and 3, more blended in 1 and 4.
- With six to eight listeners these tests are small. I read the results as estimates, in the spirit of small-N designs (Smith & Little, 2018), and report every listener.

## 5.6 Questions for you

1. Is a comparison between a hand-written and a tool version a fair test of the tool, or would you add the time-shifted version C as a control?
2. Which response would you use: a comparison scale for each pair, a forced choice, separate ratings of each version, or a continuous response during listening, like the slider in your vibrotactile study?
3. How would you measure whether sounds are heard as distinct or blended? A direct question, counting the sounds, or a detection task?
4. Are six to eight experienced listeners and 16 pairs enough? Which analysis would you choose: a test per excerpt, or a mixed model with listener and excerpt?
5. Is matching the amount of movement enough to keep the comparison fair, or should I control something else?
6. I also built short two-sound miniatures, where the rule runs in agreement, in contradiction and in a control. Would a five-minute check with them before the piece be useful, or does it make the session too long?
7. Two practical points: how would you check level and loudness at the listening position, and which ZHdK procedure applies for ethics and consent?

## References

Catena, S. (2025). The intention and reception of spatialisation: analysis, findings and discussion. *Proceedings of the Electroacoustic Music Studies Network Conference (EMS25)*, Paris.

ITU-T (1996). *Recommendation P.800: Methods for subjective determination of transmission quality*. International Telecommunication Union.

Järveläinen, H., & Larrieux, E. (2023). Vibrotactile feedback enhances perceived arousal and listening experience in music. *Proceedings of the Sound and Music Computing Conference (SMC 2023)*, Stockholm, 72–78.

Smith, P. L., & Little, D. R. (2018). Small is beautiful: In defense of the small-N design. *Psychonomic Bulletin & Review*, 25(6), 2083–2101.
