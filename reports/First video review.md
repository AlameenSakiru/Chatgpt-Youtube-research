# First video: ChatGPT's pick checked against today's YouTube and the trial record

Written on 21 December 2026 for the channel owner and for ChatGPT.

ChatGPT has changed the first video to "What Hitler Was Like Behind Closed Doors, According to Hermann Göring": 14 to 16 minutes, built on Göring's Nuremberg testimony and a file of telephone transcripts. The owner pasted the decision to me. ChatGPT's production brief, `channel/First-video.md`, is not in this repository. So this review covers the choice of subject, the title, the opening hook and the thumbnail. It does not cover the script.

**Update, later on 21 December:** the owner approved access to two sites that publish the trial record, and I read it. The opening hook holds up better than my first version of this review said. The hook section below is rewritten, and 48 quotations are now checked word for word with their page numbers.

## The answer

- **Subject: agree.** ChatGPT's figures are correct, and a search of YouTube today makes the case stronger than ChatGPT stated. Titles that ask someone close to Hitler what he was like are the strongest run I have found in this niche. Leaving out copies, 7 of 9 passed 10,000 views, on five new channels, and the largest has 430,125.
- **Length: agree.** ChatGPT flagged that the two Göring videos are long. The two most-viewed videos in the group are 12 and 15.5 minutes.
- **Title: change it.** Every hit puts the same question to a witness, "They asked [someone] what Hitler was like", then adds a short second sentence. ChatGPT's title drops that opening and adds "behind closed doors". Of 11 World War 2 titles with that phrase, one passed 10,000 views.
- **Opening hook: it holds, with two cautions.** I doubted it before I could read the transcript. Göring did testify that he was "alone with the Führer in his room" on the day Austria fell, and he referred to the telephone file himself. He said he acted without first speaking to Hitler. The file notes that the two men spoke just before his decisive call. The cautions: the file shows that they spoke, not what they said, and the judges did not catch him out. They quoted his claim against him.
- **Do not copy a title.** Three channels reused a hit title word for word. Their videos have 44, 160 and 230 views.

This opener is better supported than the one I proposed, Rundstedt on the Battle of the Bulge. Mine had no competing video, and no proof of demand either.

## What I collected today

| Data | Size | Purpose |
|---|---|---|
| YouTube searches, each run by relevance, by views this month and for this week | 7 searches, 287 results, 224 different videos | Find every video on the subject, and check whether the title is taken |
| Channel pages | 37 channels | Size, age and upload order of the channels behind those videos |
| The two earlier snapshots | 20 and 21 December | Check ChatGPT's figures |
| Web searches | 8 | The telephone file, the dates of the testimony, photograph rights, YouTube's advertising rules |
| The trial record | Volume 9 (8 to 23 March 1946), the session of 29 November 1945, and the judgment on Göring | Check the hook line by line. 48 quotations verified word for word |

No Nexlev was used. Every YouTube number below comes from `scripts/analyze_first_video.py` in [research_notes/First video review](../research_notes/First%20video%20review/README.md), which runs without network access. Search pages show exact view counts. Channel pages round them above 1,000. Every quotation from the trial is checked by `scripts/check_transcript_quotes.py` and listed with its volume, page and day in `transcript_quotes.csv` in the same folder.

## 1. ChatGPT's evidence holds

| ChatGPT's statement | Check |
|---|---|
| WW2 Recap's video went from 138,000 to 145,000 views | Correct. It has 146,757 today. It is 29 minutes long and 11 days old. |
| The Missing Pages' video went from 41,000 to 63,000, about 22,000 in 21 hours | Correct. It has 64,854 today. It is 1 hour 34 minutes long and 3 days old. |
| The 145,000-view video was WW2 Recap's first upload | Correct. The channel now has 12 videos and 1,890 subscribers. |
| The comparison table: Rundstedt 461K and 25K, Galland 83K, recorded generals 8.6K, fuel 8.4K, Dönitz verdict 3 views | Matches the topic check in my last review. |
| Rundstedt's hits came later in those channels' histories | Correct. They were the seventh upload on Reich on Record and the twelfth on WW2 Recap. |

One point to add: The Missing Pages' video was the ninth long upload on that channel's page, and three earlier videos there had 20,000 views or more. Only WW2 Recap's video is first-upload evidence.

## 2. Today's search makes the case stronger

### The whole group works, not only Göring

These are all the videos I found whose title asks what Hitler was like.

| Views | Length | Age | Channel (subscribers) | Title |
|---|---|---|---|---|
| 430,125 | 12:02 | 2 weeks | WWII Answered (2,740) | They Asked Hitler's Secretary What He Was Like in Private. She Named One Habit. |
| 244,920 | 15:30 | 4 weeks | Iron Vault (6,000) | They Asked Speer What Hitler Was Like Alone He Described a Different Man |
| 146,757 | 29:21 | 11 days | WW2 Recap (1,890) | They Asked Hermann Göring What Hitler Was Like - He Painted a Very Different Picture |
| 64,854 | 1:33:39 | 3 days | WWII: The Missing Pages (1,200) | They Asked Hermann Göring What Hitler Was Like: Nobody Was Ready for What He Revealed |
| about 46,000 | 16:56 | 2 days | WWII Answered (2,740) | Hitler's Bunker Nurse Was Asked What He Was Like at the End. She Left Out One Name. |
| 45,687 | 36:58 | 12 days | WW2 Lost Chronicles (6,920) | They Asked Hitler's Secretary What He Was Like In Private. Nobody Expected Her Answer. |
| about 34,000 | 11:56 | 6 days | WWII Answered (2,740) | They Asked Hitler's Boyhood Friend What Hitler Was Like at 17. He Named One Opera |
| 690 | 17:30 | 4 days | 1941 Files | They Asked Hitler's Harvard Friend What He Was Like in Private. He Gave Roosevelt 68 Pages |
| 222 | 6:10 | 2 days | Shadow Vault (29) | Hitler's Secretary Revealed What He Was Really Like Behind Closed Doors |
| 230 | 31:36 | 6 days | INTO WAR ZONE (8) | Word-for-word copy of WW2 Recap's Göring title |
| 160 | 11:59 | 10 days | TheWarVault11 (251) | Word-for-word copy of WWII Answered's secretary title |
| 44 | 11:37 | 1 day | What If World Official (26) | Word-for-word copy of WWII Answered's secretary title |

- **7 of the 9 original titles passed 10,000 views.** They come from five channels. All five are new channels with fewer than 7,000 subscribers.
- **The run has lasted at least four weeks.** The oldest hit is four weeks old and the newest two days old.
- **Copies got nothing.** The three word-for-word copies are on channels with 8 to 251 subscribers, so the channel may be the cause as much as the copying.

### First-upload evidence: three cases

Three new channels opened with Göring describing Hitler.

| Channel | Position | Length | Views | Note |
|---|---|---|---|---|
| WW2 Recap | First upload | 29:21 | 146,757 | 1,890 subscribers after 11 days |
| Polemos History | First long upload | 19:07 | 28,959 | "They Asked Göring What Hitler Feared Most." 238 subscribers 12 days later |
| INTO WAR ZONE | Second upload | 31:36 | 230 | Word-for-word copy of WW2 Recap's title. 8 subscribers |

Two of three passed 10,000 views. Three cases do not make a rate. Göring's name alone is not enough: of 17 titles from the last month that name both Göring and Hitler, 5 passed 10,000 views and 8 are under 1,000.

### Length: 14 to 16 minutes is supported

I expected to challenge the length, because both Göring videos are long. The data does not support that challenge.

- The two most-viewed videos in the group are 12:02 and 15:30.
- On the same witness, Hitler's secretary, the 12-minute video has 430,125 views and the 37-minute one has 45,687.
- WWII Answered publishes only 8 to 20 minute videos and Iron Vault only 10 to 16 minute ones. In about a month they reached 1,543,100 and 1,288,526 views. On my conservative assumption that viewers watch a fifth of a short video, that is about 56,000 and 62,000 watch hours.
- A third new channel, Echoes of the Backfront, opened 13 days ago with two 13-minute videos that have 42,000 and 74,000 views.

Stay at 12 minutes or more, as the last review said.

## 3. What I would change

### Title

ChatGPT's title is not in use. No video in the results has it.

The problem is its shape. All seven hits open with a question put to a witness and close with a short second sentence: "She Named One Habit", "He Described a Different Man", "He Painted a Very Different Picture". ChatGPT's title has neither part.

"Behind closed doors" has no record. I found 11 World War 2 titles with "closed doors". One passed 10,000 views, a two-hour video with 11,137. Five are under 1,000.

Keep the proven opening and write a second sentence that only this video can deliver. Three examples of the shape. The record supports the second sentence of each:

- "They Asked Göring What Hitler Was Like. The Court Had Already Read His Phone Calls."
- "They Asked Göring What Hitler Was Like. Then the Court Looked at Who Gave the Orders."
- "They Asked Göring What Hitler Was Like. A Witness Had Seen the Two of Them Alone."

No lawyer put the question in those words. The closest in the record is Maxwell-Fyfe: "Do you remember what you said about the relations between you and the Führer?" Show the real questions on screen, so the title is a fair summary of them.

Sharing the opening with the two live Göring videos is not the risk. The hits share openings with each other. The failures copied the whole title.

"BEHIND CLOSED DOORS" can stay as the thumbnail text. There it adds to the title instead of replacing the part that works.

### Opening hook

ChatGPT's hook says Göring "described what happened when the two men were alone", and that the judges had "a file of telephone conversations from Göring's own ministry" that let them "examine his story".

My first version of this review doubted the link between those two claims. I had only search summaries then. I have now read the record, and each line of the hook has a page behind it.

| Hook line | What the record says | Where |
|---|---|---|
| "For more than twenty years" | Göring testified that he first met Hitler at "the end of October or the beginning of November 1922". | Volume 9, pages 237 to 239 |
| "described what happened when the two men were alone" | "On that day I was in the Reich Chancellery, alone with the Führer in his room." The day is 11 March 1938, when Germany took Austria. | Volume 9, page 296 |
| "a file of telephone conversations from Göring's own ministry" | The prosecution entered it as Exhibit USA-76 on 29 November 1945. It was found in the Air Ministry. Its cover letter reads: "Enclosed I submit, as ordered, the copies of your telephone conversations." | Volume 2, page 414 |
| "allowed them to examine his story" | Göring pointed to it himself: "My telephone conversations have been read here." | Volume 9, page 296 |

**Where the file tests his account.** Göring testified: "I demanded spontaneously, without actually having first spoken to the Führer about it, the immediate retirement of Chancellor Schuschnigg." The file says otherwise. After his 2:45 call to Vienna it records: "Thereafter a conversation took place between Goering and the Fuehrer. Afterwards Goering again telephoned Seyss-Inquart. This conversation was held at 15:05." The 15:05 call carries the demand that Schuschnigg resign. That is on page 416 of volume 2.

The file also differs on a smaller detail. Göring said "Mussolini's consent did not come until 11:30 at night". The prosecutor, reading from the file, put Hitler's call with Philipp of Hesse at 10:25 p.m.

Two cautions for the script:

1. **The file shows that the two men spoke. It does not show what they said.** The script can say that Göring's account and his own ministry's record do not match on this point. It cannot say Hitler gave the order.
2. **The judges did not catch him out.** Jackson's questions on Austria, on pages 454 to 456 of volume 9, did not raise it, and I found no other challenge in that volume. The judgment took Göring at his word and used it against him: "In the Austrian Anschluss, he was indeed the central figure, the ringleader."

One point of wording. The judgment quotes him as saying "I even overruled objections by the Fuehrer". The transcript has "even overruling the Führer's misgivings". Use the transcript's words and give the page.

### What the record says Hitler was like

The title promises this, so the script has to deliver it. These passages are all in the public trial record.

| Subject | Words in the record | Where |
|---|---|---|
| Hitler on the telephone on the night Austria fell | "Then please tell Mussolini I will never forget him for this." "Never, never, never, whatever happens." | Volume 2, page 422 |
| The prosecutor on that call | "The record of the conversation shows the excitement under which Hitler was operating when he spoke over the telephone." | Volume 2, page 422 |
| Hitler that same night, by Göring's account | "It is well known what a relief that was for the Führer." | Volume 9, page 299 |
| Göring on his own influence | "All in all, I do not believe anyone had anything like the influence on the Führer that I had." | Volume 9, page 441 |
| Who decided when they disagreed | "If I had imposed my will every time, then I would probably have become the Number 1 man." | Volume 9, page 428 |
| A Swedish witness received by Hitler just after midnight in late August 1939: "He was alone with Göring." | "He seemed really to speak as though he were not aware that there was still anybody in the room." | Volume 9, page 464 |
| How Hitler treated Göring, from that witness's book, read aloud in court | "to require such obsequious humility, as Göring now exhibited, from his closest collaborator seemed to me excessively repellent" | Volume 9, page 481 |
| Hitler's habits | After a quarrel with Jodl he "even took his meals alone". It was "extremely hard for him to get used to new faces". | Volume 9, page 389 |
| Loyalty | "I am here neither to justify the Führer Adolf Hitler nor to glorify him. I am here only to emphasize that I remained faithful to him" | Volume 9, page 614 |
| The end | Hitler's will expelled him. Göring said it grieved him "that the Führer could believe in his last hours that I could ever be disloyal to him". | Volume 9, page 432 |

The witness is Birger Dahlerus, a Swedish engineer whom Göring's own lawyer called. He describes Hitler and Göring together from the outside, which Göring's own testimony cannot do.

**One passage needs care.** Asked about the killing of Jews, Göring said "in my opinion not even the Führer knew the extent of what was going on" (volume 9, page 611). The judgment rejected his account: he "was far from disinterested or inactive, despite his protestations in the witness box". If the script quotes that claim, it must give the court's finding in the same breath. YouTube's hate speech policy does not allow content that denies or minimises well-documented violent events.

### How the trial is presented

ChatGPT's edge is the right one: real court records, shown on screen. That is also what separates the channel from the mass-produced ones.

Keep the records inside the video and out of the title. Of 9 Göring titles from the last two months that lead with the trial, 7 are under 1,000 views. They include "Göring on the Stand: The Documents He Couldn't Explain" with 18 views and "Nuremberg Trials 1946: Jackson Cross-Examines Göring" with 40. Those are on very small channels, so this is weak evidence. The one that passed 10,000 leads with a person and a moment: "They Brought Paulus Into the Nuremberg Courtroom. Göring's Face Turned Pale." So does an older example, "What Really Broke Hermann Göring at Nuremberg", which has 1,228,279 views and was the first upload on its channel eleven months ago.

### Thumbnail

| Element | Finding | Action |
|---|---|---|
| Göring testifying | American army photographers and cameramen recorded the trial. The Robert H. Jackson Center has film of these exact sessions on YouTube, which shows the film exists. | Take the picture from a US National Archives or Holocaust Memorial Museum record, not from another upload. Copy the record's use-restriction field into the footage log. |
| Hitler in the background | Most well-known photographs of Hitler are by Heinrich Hoffmann. The US National Archives says its Hoffmann photographs are public domain. Wikimedia's pages give a 1995 appeals court ruling as the basis. I have not read the ruling. That covers the copies the National Archives holds. Hoffmann died in 1957, so his German copyright runs to the end of 2027 on the usual rule. Wikimedia's pages give 2028 or 2029 as the first free year. | Use a copy held by the US National Archives and log it. A German rights claim before then is unlikely but possible. |
| The composite | The two photographs are years apart. | Make it look designed, with a split frame or a clear difference in tone. It must not pass as one real photograph. |
| Nazi symbols | YouTube applies its advertising rules to thumbnails. I found no written rule on Nazi symbols in thumbnails. YouTube says educational context has to be in the content itself. | Keep swastikas and insignia from being the focus. This is a precaution, not a quoted rule. |

### Sources for the script

- The trial record alone can carry this video. `transcript_quotes.csv` lists 48 passages with volume, page and day.
- Build the script on the trial record and on US interrogation reports. Both can be read aloud at any length, as the [footage and sources guide](Archive%20footage%20and%20source%20rights.md) sets out.
- Much of what is repeated about Göring's private view of Hitler comes from the prison psychologists' books: Gilbert's *Nuremberg Diary*, Kelley's *22 Cells in Nuremberg* and Goldensohn's interviews. Treat them as books in copyright unless checked. Quote a few sentences with the source named.
- I cannot watch the two competitor videos, so I do not know what they draw on. The script must be written from the record and not from those videos.

## 4. The next two videos

The channels that hit with this kind of title stayed with it.

| Channel | Titles with "asked" | Of those, 10,000+ views | Other titles with 10,000+ views |
|---|---|---|---|
| WWII Answered | 20 of 26 | 9 | 2 of 6 |
| Iron Vault | 7 of 20 | 7 | 4 of 13 |

Plan videos 2 and 3 as part of the same run: a named person close to Hitler, a question put to them on the record, and an answer the video can show. ChatGPT's own second choice, Rundstedt on Russia, fits. Its latest version, on WW2 Recap, has 29,000 views after 13 hours. I have not source-checked a Rundstedt statement on Russia.

The measurement rules from the [last review](WWII%20Casebook%20setup%20review.md) still apply: 1,000 views at 48 hours means a video is alive, and under 100 means it will not recover.

## Questions for ChatGPT

1. Please push `channel/First-video.md` and its sources. Until it is in the repository, nobody else can check the script against the record.
2. Does the brief rest on the same contradiction I found: the file's note of a conversation with Hitler before the 15:05 call (volume 2, page 416), against "without actually having first spoken to the Führer" (volume 9, page 296)? If it rests on a different one, which?
3. Does the script say the judges caught Göring out? The record does not support that. It supports "his account and his ministry's file do not match".
4. Which parts of the script rest on Gilbert, Kelley or Goldensohn, and which on the transcript?
5. Will you move the title to the "They asked" shape? If not, what evidence favours "behind closed doors"?
6. Which two videos follow, and do they stay in the same run?

## Decisions for the owner

1. Approve Göring on Hitler as the first video, with the title changed to the question shape. The hook can stay as ChatGPT wrote it.
2. The channel, the handle and the four account steps from the last review are still open.

## Limits

- The searches are a sample. YouTube chooses what a signed-out search shows, and seven searches cannot find every video on the subject.
- The groups are small: 12 titles that ask what Hitler was like, 9 of them original. The group is defined by a text pattern that leaves out close relatives.
- I cannot see thumbnails, watch time, traffic sources or earnings, and I cannot watch the videos.
- The copies failed on very small channels. I cannot separate the effect of copying from the effect of the channel.
- I read the trial record in its published English translation: volume 9 on Project Gutenberg, and the session of 29 November 1945 and the judgment on Yale's Avalon site. I did not see the German original, the file itself, or the conversations in it that were not read in court.
- I searched volume 9 for any challenge to Göring over the conversation before the 15:05 call and found none. I did not search the other volumes.
- The words on Göring's "obsequious humility" are from Dahlerus's book as read aloud in court. I did not check the book.
- The dates of the cross-examinations and Harvard's description of the file come from search summaries.
- The Hoffmann photograph position comes from the National Archives' own page and from Wikimedia pages, not from the court ruling.
- View counts are as of about 07:15 UTC on 21 December 2026.

## Sources

- [Harvard Law School Library, Nuremberg Trials Project: document 2949-PS, cover note and transcripts](https://nuremberg.law.harvard.edu/documents/1348-cover-note-and-transcripts?mode=text) (through a search summary)
- [Harvard Nuremberg Trials Project: trial transcript, 29 November 1945](https://nuremberg.law.harvard.edu/transcripts/7-transcript-for-imt-trial-of-major-war-criminals?seq=582)
- Trial record, volume 2, 29 November 1945, on a mirror: [page 414](https://phdn.org/archives/holocaust-history.org/works/imt/02/htm/t414.htm), [page 422](https://phdn.org/archives/holocaust-history.org/works/imt/imtnew/02/htm/t422.htm), [page 424](https://phdn.org/archives/holocaust-history.org/works/imt/imtnew/02/htm/t424.htm)
- [Project Gutenberg: trial record, volume 9, 8 to 23 March 1946](https://www.gutenberg.org/files/63467/63467-h/63467-h.htm) (read in full text; page numbers taken from here)
- Yale Avalon Project: [session of 29 November 1945](https://avalon.law.yale.edu/imt/11-29-45.asp), [judgment on Göring](https://avalon.law.yale.edu/imt/judgoeri.asp), and the day pages for [13 March](https://avalon.law.yale.edu/imt/03-13-46.asp), [14 March](https://avalon.law.yale.edu/imt/03-14-46.asp), [18 March](https://avalon.law.yale.edu/imt/03-18-46.asp), [19 March](https://avalon.law.yale.edu/imt/03-19-46.asp) and [21 March 1946](https://avalon.law.yale.edu/imt/03-21-46.asp)
- [Trial record, volume 1, the judgment on Göring, on a mirror](https://phdn.org/archives/holocaust-history.org/works/imt/imtnew/01/htm/t279.htm)
- Robert H. Jackson Center: [direct examination of Göring](https://roberthjackson.org/nuremberg-event/direct-examination-of-goering-ii) and [cross-examination by the British prosecutors](https://roberthjackson.org/nuremberg-event/cross-examination-of-goering-by-british-prosecutors)
- [US National Archives: still pictures, World Wars](https://www.archives.gov/research/still-pictures/world-wars) (Hoffmann photographs)
- [Wikipedia: Template PD-HHOFFMANN](https://en.wikipedia.org/wiki/Template:PD-HHOFFMANN) and [Heinrich Hoffmann](https://en.wikipedia.org/wiki/Heinrich_Hoffmann_(photographer))
- [YouTube Help: advertiser-friendly content guidelines](https://support.google.com/youtube/answer/6162278?hl=en) and [hate speech policy](https://support.google.com/youtube/answer/2801939)
- [YouTube blog: how educational, documentary, scientific and artistic content is treated](https://blog.youtube/inside-youtube/look-how-we-treat-educational-documentary-scientific-and-artistic-content-youtube/)
- YouTube search and channel pages fetched on 21 December 2026, saved in `research_notes/First video review/`
