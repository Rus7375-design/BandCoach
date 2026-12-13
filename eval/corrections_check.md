# Check of corrections (done by the coding agent, not by us)

Few-shot corrections for 15 test essays (`python eval/corrections_sample.py`).

Quote check: 113 of 114 suggested corrections quoted the essay correctly (99%); 1 was dropped before reaching the user.

**How this was checked.** PLAN.md planned a manual check by both members. On 13 Dec there
was no time, so the Y/N marks below were given by the coding agent (Claude Code, Opus 5.5)
using the rubric: *Real error?* the quoted fragment is really wrong (not just style);
*Fix correct?* the fix is correct and keeps the meaning; *Reason clear?* a student would
understand the reason. This is an LLM judging an LLM, so it is weaker evidence than a human
check; the human spot-check below measures how far we agree with it (see DECISIONS.md).

**Result (agent):** real errors 104 / 113 (92%), correct fixes 101 / 113 (89%), clear reasons 102 / 113 (90%).

Main problems the agent found:
- On a garbled essay (286) most "fixes" guess what the writer meant and invent content.
- Some fixes change the meaning: "pricy of music" (probably *piracy*) became "pricy music" (261-7);
  "media" became "television" (272-1); "most" became "many" (377-1); "Firstly," got a whole invented sentence (377-7).
- Some "errors" are style preferences, not mistakes ("academy", "the old days", "both the views").
- One item is not a correction at all: the corrected text equals the original (377-8).
- Some reasons do not match the fix (436-1, 489-8, 217-3).

## Human spot-check (fill in)

Each of us checks the rows below in the tables and writes whether we agree with all three
of the agent's marks for that row (Y) or not (N, and which mark we would change).

| Row (essay-#) | Fragment | Dosymzhan agrees? | Rustam agrees? |
|---|---|---|---|
| 186-3 | who are seeking for crucial information | Y | Y |
| 186-5 | which just a small number of students can make it | Y | Y |
| 82-2 | from your academy | Y | Y |
| 82-7 | instead of including conversational potential as a must-have | Y | Y |
| 82-8 | This is because this type of document reflects clearly your  | N | Y |
| 261-4 | it may not be able to invest on the more tracks after bear a | Y | Y |
| 261-8 | the download of the music should be through the original lin | Y | Y |
| 428-2 | there are two main reasons is now believing that it can only | Y | Y |
| 428-3 | what exactly children needs to do in their upcoming times | Y | Y |
| 428-5 | Proof themselves as a best workers | Y | Y |
| 428-7 | In addtion, children who are gifted they can be a businessma | Y | Y |
| 272-5 | In other words, spending a considerable amount of time | Y | Y |
| 217-6 | each person is knowing what decisions made them better | Y | Y |
| 69-4 | we will discuss both the views and provide evidence on why i | Y | Y |
| 69-7 | to acquire a job in the field of doctor | Y | Y |

**Agreement (fill in):** Dosymzhan 14 / 15, Rustam __ / 15.

## Essay 489 — label 4.0, predicted 5.0 (task_response 5.0, coherence_cohesion 5.0, lexical_resource 5.0, grammatical_range_accuracy 4.0)

| # | Original | Corrected | Reason | Real error? | Fix correct? | Reason clear? |
|---|---|---|---|---|---|---|
| 1 | everyone needs money for the their survival | everyone needs money for their survival | 'the' and 'their' cannot both be used here; use only the possessive 'their'. | Y | Y | Y |
| 2 | it's duty of a organization | it's the duty of an organization | 'duty' needs 'the' here, and 'an' is used before a vowel sound. | Y | Y | Y |
| 3 | if a enterprise gets its raw material | if an enterprise gets its raw material | Use 'an' before a word beginning with a vowel sound. | Y | Y | Y |
| 4 | if a business perform it's duty very well | if a business performs its duty very well | 'business' is singular, so the verb needs '-s', and 'its' is the possessive form without an apostrophe. | Y | Y | Y |
| 5 | sometime social responsibility | sometimes social responsibility | 'sometimes' is the adverb meaning 'from time to time'; 'sometime' means 'at some point in the past or future'. | Y | Y | Y |
| 6 | it give job to numerous people | it gives jobs to numerous people | The singular subject 'it' needs the verb 'gives', and 'jobs' should be plural after 'numerous'. | Y | Y | Y |
| 7 | it's a duty of company | it's the duty of a company | The singular noun 'company' needs an article, and the phrase reads more naturally with 'the duty'. | Y | Y | Y |
| 8 | On the other hand , sometime social responsibility  creates loss for a company | On the other hand, social responsibility sometimes creates a loss for a company | The second paragraph should contrast with the first, so the sentence should say that social responsibility sometimes costs money, with correct spacing and an article before 'loss'. | Y | Y | N |

## Essay 194 — label 4.5, predicted 5.5 (task_response 5.5, coherence_cohesion 5.5, lexical_resource 5.0, grammatical_range_accuracy 5.0)

| # | Original | Corrected | Reason | Real error? | Fix correct? | Reason clear? |
|---|---|---|---|---|---|---|
| 1 | far more disadvantages rather then advantages | far more disadvantages than advantages | Use 'than' for comparisons; 'then' is for time or sequence. | Y | Y | Y |
| 2 | Having a child late in life helps couple to strengthen | Having a child late in life helps couples to strengthen | After 'helps', use the plural 'couples' or add 'a couple' with the verb agreeing. | Y | Y | Y |
| 3 | As babies tend to be more energetic, thereby indirectly tiring parents. | Babies tend to be more energetic, which indirectly tires their parents. | This is a sentence fragment because the main clause is missing; the corrected version has a complete verb. | Y | Y | Y |
| 4 | there can also be generation gap between the children and parents | there can also be a generation gap between the children and parents | The singular countable noun 'generation gap' needs the article 'a'. | Y | Y | Y |
| 5 | the baby could be born with certain disability for example downs syndrome | the baby could be born with a certain disability, for example Down's syndrome | 'Disability' needs an article here, the example needs a comma, and 'Down's syndrome' needs an apostrophe and capital D. | Y | Y | Y |
| 6 | Older parents would also require more physical strength that would be required to raise a baby. | Older parents would also require more physical strength to raise a baby. | The repeated 'would be required' is redundant; the shorter phrase is clearer. | Y | Y | Y |

## Essay 186 — label 7.5, predicted 6.0 (task_response 6.0, coherence_cohesion 6.0, lexical_resource 6.0, grammatical_range_accuracy 5.5)

| # | Original | Corrected | Reason | Real error? | Fix correct? | Reason clear? |
|---|---|---|---|---|---|---|
| 1 | essential with students who always up to the ears | essential for students who are always up to their ears | The preposition should be 'for', and the clause needs a verb ('are') and the correct possessive ('their ears'). | Y | Y | Y |
| 2 | have an access to the unlimited sources | have access to unlimited sources | 'Access' is used without 'an' and takes 'to', and 'unlimited' needs no article before it. | Y | Y | Y |
| 3 | who are seeking for crucial information | who are seeking crucial information | The verb 'seek' takes a direct object without 'for'. | Y | Y | Y |
| 4 | it is time-lacking for both students and professors to communicate with each other | there is little time for both students and professors to communicate with each other | 'Time-lacking' is not a natural word here, and the sentence needs a clearer structure. | Y | Y | Y |
| 5 | which just a small number of students can make it | which only a small number of students can achieve | The relative clause needs a clear object and a more natural verb, and 'make it' is informal and unclear. | Y | Y | Y |
| 6 | first things may appear on the top are gaming badges, media, following are notifications from social network and pop-up advertises | the first things that may appear on the top of the screen are gaming badges and media, followed by notifications from social networks and pop-up advertisements | This sentence lacks a clear subject and structure, and 'advertises' should be the noun 'advertisements'. | Y | Y | Y |
| 7 | which plays an integral part in their understanding the lessons | which plays an integral part in their understanding of the lessons | The noun 'understanding' needs 'of' before the object. | Y | Y | Y |
| 8 | which merely traditional classes can afford | which only traditional classes can offer | 'Afford' does not fit here; 'offer' is the natural verb for disadvantages that only traditional classes provide. | N | Y | N |

## Essay 82 — label 8.5, predicted 6.5 (task_response 6.5, coherence_cohesion 6.5, lexical_resource 6.0, grammatical_range_accuracy 6.0)

| # | Original | Corrected | Reason | Real error? | Fix correct? | Reason clear? |
|---|---|---|---|---|---|---|
| 1 | our professionals will help us most in handling tasks | our academic qualifications will help us most in handling tasks | "Professionals" means people, but the essay is arguing about qualifications. | Y | Y | Y |
| 2 | from your academy | from your university | The usual word for where you study a degree is "university" or "college". | N | Y | Y |
| 3 | to consolidate their employees' communication and English qualities | to improve their employees' communication and English skills | "Consolidate" does not fit here, and "qualities" should be "skills" when talking about abilities. | Y | Y | Y |
| 4 | people can ongoingly learn soft abilities | people can continuously learn soft skills | "Continuously" is the natural adverb, and "soft skills" is the standard term. | Y | Y | Y |
| 5 | just being decent in sociability doesn't help you anything | being good at socialising does not help you at all | This is more natural and precise than "decent in sociability" and "anything". | Y | Y | N |
| 6 | right at the first round of employment, programmers are required to finish at least a good Bachelor's degree in computer science in order to pass | programmers are usually required to hold at least a bachelor's degree in computer science to pass the first round of recruitment | "Finish... to pass" is unclear, and "hold a degree" is the correct collocation. | Y | Y | Y |
| 7 | instead of including conversational potential as a must-have criterion | instead of making conversational ability a must-have criterion | "Including... as a criterion" is awkward, and "conversational ability" is more natural. | N | Y | Y |
| 8 | This is because this type of document reflects clearly your level | This is because such documents clearly reflect your level | The sentence is repetitive and the adverb "clearly" sits awkwardly before the object. | Y | Y | Y |

## Essay 261 — label 4.0, predicted 5.0 (task_response 5.0, coherence_cohesion 5.0, lexical_resource 4.5, grammatical_range_accuracy 4.5)

| # | Original | Corrected | Reason | Real error? | Fix correct? | Reason clear? |
|---|---|---|---|---|---|---|
| 1 | Some beleive it puts great effect on the whole music industry | Some believe it has a great effect on the whole music industry | "Believe" is spelled with "ie", and the collocation is "has an effect on", not "puts great effect on". | Y | Y | Y |
| 2 | financial lose to the company may lead to be bankrupt | financial loss to the company may lead to bankruptcy | "Loss" is the noun ("lose" is a verb), and the noun for the state is "bankruptcy". | Y | Y | Y |
| 3 | Producer spend alot of money to hire artists | Producers spend a lot of money to hire artists | The subject needs a plural noun agreeing with "spend", and "a lot" is two words. | Y | Y | Y |
| 4 | it may not be able to invest on the more tracks after bear a great loss | it may not be able to invest in more tracks after bearing a great loss | Use "invest in" and a gerund after the preposition "after". | Y | Y | Y |
| 5 | singers do not affect by these minor loss | singers are not affected by these minor losses | The passive "are affected by" is needed, and "losses" should be plural after "these". | Y | Y | Y |
| 6 | So, they just need of popularity despite of having a big bag of money.there are many tracks | So, they just need popularity despite having a big bag of money. There are many tracks | "Need" takes no "of", "despite" takes no "of", and a new sentence needs a space and a capital letter. | Y | Y | Y |
| 7 | idea to recreate themselves through a pricy of music could put bad effects on the income of the creaters of music album | the idea of recreating themselves through pricy music could have bad effects on the income of the creators of music albums | This needs "of" plus a gerund, the correct spelling "creators", and better word choice for "pricy music". | Y | N | N |
| 8 | the download of the music should be through the original links only | music should only be downloaded through original links | The passive "be downloaded" is more natural and "only" should come before the verb. | N | Y | Y |

## Essay 105 — label 5.0, predicted 5.5 (task_response 5.5, coherence_cohesion 6.0, lexical_resource 5.5, grammatical_range_accuracy 5.0)

| # | Original | Corrected | Reason | Real error? | Fix correct? | Reason clear? |
|---|---|---|---|---|---|---|
| 1 | Modern days with the shift of lifestyle and priorities | In modern times, with the shift of lifestyle and priorities | The opening needs a standard prepositional phrase, and 'modern days' is not a natural expression. | Y | Y | Y |
| 2 | Studies has shown there are several factors contribute to this trend | Studies have shown that several factors contribute to this trend | 'Studies' takes a plural verb, and 'that' is needed before the clause. | Y | Y | Y |
| 3 | children gets a decent tertiary education | children get a decent tertiary education | 'Children' is plural, so the verb must not take the third-person -s. | Y | Y | Y |
| 4 | This, is only a tip of the ice berg | This is only the tip of the iceberg | Remove the comma between subject and verb, and use the fixed idiom 'iceberg' as one word with 'the'. | Y | Y | Y |
| 5 | couples choose to get married late will eventually starting the parenthood journey late | couples who choose to get married late will eventually start the parenthood journey late | A relative pronoun is needed, and 'will' must be followed by a base verb, not 'starting'. | Y | Y | Y |
| 6 | many view having children as a enormous task in life | many view having children as an enormous task in life | Use 'an' before a vowel sound. | Y | Y | Y |
| 7 | it brings more advantageous as it allows | it brings more advantages as it allows | The noun 'advantages' is needed after 'more', not the adjective 'advantageous'. | Y | Y | Y |
| 8 | Consequently, this increases living expense. | Consequently, this increases living expenses. | 'Expenses' needs the plural form when referring to costs in general. | Y | Y | Y |

## Essay 436 — label 4.0, predicted 4.0 (task_response 4.0, coherence_cohesion 4.0, lexical_resource 4.0, grammatical_range_accuracy 3.5)

| # | Original | Corrected | Reason | Real error? | Fix correct? | Reason clear? |
|---|---|---|---|---|---|---|
| 1 | In my opinion, This can not be acceptable for youngsters who attempt to live on their own. | In my opinion, this is not acceptable for youngsters who are trying to live on their own. | The writer's position is unclear here, so the sentence needs a clear, grammatical statement of view. | Y | Y | N |
| 2 | This essay partially agree with this topic and will discuss both views | This essay partially agrees with this topic and will discuss both views. | The verb must agree with the singular subject 'This essay', and the sentence needs a full stop. | Y | Y | Y |
| 3 | It can reduce an expenditure of community organization who works for public without paid | It can reduce the expenses of community organisations that work for the public without pay | Use the plural noun 'organisations', the relative pronoun 'that', and the noun 'pay' rather than the verb 'paid'. | Y | Y | Y |
| 4 | some community group who works for a charity | some community groups that work for a charity | The plural subject needs a plural noun and the correct relative pronoun. | Y | Y | Y |
| 5 | can contribute youngsters to gain essential skill and social skill | can help youngsters gain essential and social skills | 'Contribute' is the wrong verb here, and 'skill' should be plural in this context. | Y | Y | Y |
| 6 | This can be seen as a positive affect to the community | This can be seen as a positive effect on the community | 'Effect' is the noun needed here, and 'on' is the usual preposition after it. | Y | Y | Y |
| 7 | it also can exhaust them in case it is hard work or some work that requires them to use their force | it can also be exhausting if the work is physically hard | The original wording is unnatural and the grammar is awkward; 'exhausting' and 'physically hard' express the idea more precisely. | Y | Y | Y |
| 8 | these both views could have beneficial positive effects to young people | both views could have beneficial effects on young people | 'Beneficial' and 'positive' repeat each other, and the preposition should be 'on'. | Y | Y | Y |

## Essay 377 — label 4.0, predicted 2.5 (task_response 2.0, coherence_cohesion 2.5, lexical_resource 3.0, grammatical_range_accuracy 3.0)

| # | Original | Corrected | Reason | Real error? | Fix correct? | Reason clear? |
|---|---|---|---|---|---|---|
| 1 | most residents turn to focus on the history of the places | many residents have come to focus on the history of the places | The verb form and wording need to describe a trend clearly, and 'most' overstates it. | Y | N | N |
| 2 | especially the are that they are living | especially the area that they are living in | The word 'are' should be 'area', and the sentence needs 'in' at the end. | Y | Y | Y |
| 3 | This essay will be going to examine | This essay will examine | 'Will' already shows the future, so 'be going to' is unnecessary. | Y | Y | Y |
| 4 | where is the best place to find out more information | where the best place to find more information is | Embedded questions use normal word order, not question order. | Y | Y | Y |
| 5 | There are many main ideas that convince people | There are many reasons that encourage people | 'Convince' means persuade someone of a fact, and 'main ideas' is vague; 'reasons' and 'encourage' fit the task. | Y | Y | Y |
| 6 | about the old days of their places | about the past of their places | 'The old days' is informal and imprecise; 'the past' is the natural academic phrase. | N | Y | Y |
| 7 | Firstly, | Firstly, some people are curious about the history of their homes because the surviving buildings are rare. | The sentence is unfinished, so the first main reason is never explained. | Y | N | Y |
| 8 | The best way for people to explore, I believe, is to ask the elderly in their neighbourhood. | The best way for people to explore, I believe, is to ask the elderly in their neighbourhood. | This sentence is accurate, but the essay needs developed body paragraphs before and after it to answer both parts of the question. | N | N | N |

## Essay 286 — label 6.0, predicted 3.0 (task_response 3.0, coherence_cohesion 3.0, lexical_resource 2.5, grammatical_range_accuracy 3.0)

| # | Original | Corrected | Reason | Real error? | Fix correct? | Reason clear? |
|---|---|---|---|---|---|---|
| 1 | some families are worth it such managers world undermine faculty social standing | others believe such criticism would undermine teachers' social standing | The idea is garbled, so the writer's point about the opposing view is lost; state it in plain words. | Y | N | Y |
| 2 | I strongly agree with the former opinion and this essay to express my justification. | I strongly agree with the former opinion, and this essay will explain my reasons. | The sentence is missing a verb, so it does not say what the essay will do. | Y | Y | Y |
| 3 | why I don't send population should gouge their supervisors | why students should not criticise their teachers | The words do not form a meaningful phrase, and the key term 'students' is replaced with 'population'. | Y | N | Y |
| 4 | Jacksonville further invokes electric dirt to go to bed to the students' attention | Furthermore, some schools use online platforms to attract students' attention | The sentence uses unrelated words and does not express a real idea, so it needs to be rewritten with accurate vocabulary. | Y | N | Y |
| 5 | In ,addition some enrollment go-to tutorial lessons | In addition, some students attend online tutorial lessons | Put the comma after 'In addition', and use 'students' instead of 'enrollment'. | Y | N | Y |
| 6 | As hiring sink school not major enough to criticize assistant science the negative feedbacks are by setting an immersion feeling rather than seats | Critics argue that public criticism of teachers in class creates a negative atmosphere and damages classroom discipline | The sentence is incoherent, so its meaning cannot be followed; the point should be stated directly. | Y | N | Y |
| 7 | Is therefore I said his opinions on this approach ultimately improves | Therefore, I believe this approach ultimately improves | The grammar is broken, and the conclusion needs a correct subject, verb and comma. | Y | Y | Y |
| 8 | the assessment of fault by service not only help tune teaching techniques | the evaluation of teachers' mistakes not only helps to improve teaching methods | The subject-verb agreement is wrong, and 'service' and 'fault' do not fit the meaning of the sentence. | Y | N | Y |

## Essay 64 — label 8.5, predicted 6.5 (task_response 6.5, coherence_cohesion 6.5, lexical_resource 6.5, grammatical_range_accuracy 6.0)

| # | Original | Corrected | Reason | Real error? | Fix correct? | Reason clear? |
|---|---|---|---|---|---|---|
| 1 | the obvious reason for recommending working right after completing school, is the success | the obvious reason for recommending working right after completing school is the success | Do not put a comma between the subject and its verb. | Y | Y | Y |
| 2 | the reasons of their pitfalls and success | the reasons for their pitfalls and successes | Use 'reasons for' and make 'success' plural to match 'pitfalls'. | Y | Y | Y |
| 3 | it is incorrect to bias one's opinion, keeping in mind, only a few successful people | it is incorrect to base one's opinion on only a few successful people | 'Bias' is the wrong word here, and the sentence needs 'on' rather than a comma-separated fragment. | Y | Y | Y |
| 4 | an extensive survey conducted on 1000 executives of mid-sized companies, demonstrated that | an extensive survey of 1,000 executives from mid-sized companies demonstrated that | The phrasing is clumsy, and the sentence reads better with 'of' and 'from' and a comma-formatted number. | Y | Y | N |

## Essay 287 — label 4.0, predicted 5.0 (task_response 5.0, coherence_cohesion 5.0, lexical_resource 5.0, grammatical_range_accuracy 4.5)

| # | Original | Corrected | Reason | Real error? | Fix correct? | Reason clear? |
|---|---|---|---|---|---|---|
| 1 | where teaches plays vital role | where teachers play a vital role | The noun needs to be plural and the verb must agree with it, and 'play' is the correct verb here. | Y | Y | Y |
| 2 | students are encourage to evaluate | students are encouraged to evaluate | After 'are' the passive form needs the past participle 'encouraged'. | Y | Y | Y |
| 3 | students has liberty to judge | students have liberty to judge | 'Students' is plural, so it takes the verb 'have'. | Y | Y | Y |
| 4 | considered to be another parents who gives valuable lessons to child | considered to be like other parents who give valuable lessons to children | Teachers are compared to parents, not called parents, and the verb and noun need plural agreement. | Y | Y | Y |
| 5 | Nowdays this process has been changed drastically | Nowadays this process has changed drastically | The correct spelling is 'nowadays', and the present perfect active is more natural here. | Y | Y | Y |
| 6 | validate the on going process | monitor the ongoing process | 'Ongoing' is one word, and 'validate' is the wrong word for checking how teachers perform. | Y | Y | Y |
| 7 | both aspects are beneficial if one is true to himself/herself in order to judge an experienced person | both approaches can be beneficial if students judge teachers honestly and fairly | The idea is unclear and the pronouns shift, so the sentence should state plainly what makes the approach work. | Y | Y | Y |

## Essay 428 — label 5.5, predicted 4.0 (task_response 4.0, coherence_cohesion 4.0, lexical_resource 3.5, grammatical_range_accuracy 3.5)

| # | Original | Corrected | Reason | Real error? | Fix correct? | Reason clear? |
|---|---|---|---|---|---|---|
| 1 | are used for children only purchase to be a good citizens | are used only to make children good citizens | The phrase 'purchase to be' is wrong here, and 'citizens' needs to agree with 'a good' (or drop the article). | Y | Y | Y |
| 2 | there are two main reasons is now believing that it can only use in to be a good person and worklife | there are two main reasons why people now believe that it can only be used to make a good person and worker | The sentence needs a clear subject-verb structure, the correct passive 'be used', and the word 'worker' instead of 'worklife'. | Y | Y | Y |
| 3 | what exactly children needs to do in their upcoming times | what children need to do in their future | 'Children' is plural, so it takes the verb 'need', and 'upcoming times' is unnatural for 'future'. | Y | Y | Y |
| 4 | if children wants to live a better life then have to do as much hard work they didn't | if children want to live a better life, they have to work as hard as their parents did | The subject must agree with the verb, the pronoun needs a subject, and the comparison is unclear as written. | Y | N | Y |
| 5 | Proof themselves as a best workers | They prove themselves to be the best workers | The verb needs the correct form 'prove', and 'the best workers' does not take 'a'. | Y | Y | Y |
| 6 | children are now getting access all of the facilities they want | children now have access to all the facilities they want | The noun 'access' needs the preposition 'to', and 'have access' is the natural collocation. | Y | Y | Y |
| 7 | In addtion, children who are gifted they can be a businessman | In addition, gifted children can become businessmen | 'Addition' is misspelt, and the relative clause with a repeated subject is unnecessary. | Y | Y | Y |
| 8 | magnify the light of every single children brain | develop the mind of every child | The metaphor is unclear, and 'children' is wrong after 'single' (it should be 'child'). | Y | Y | Y |

## Essay 272 — label 5.5, predicted 6.0 (task_response 6.0, coherence_cohesion 6.0, lexical_resource 6.0, grammatical_range_accuracy 5.5)

| # | Original | Corrected | Reason | Real error? | Fix correct? | Reason clear? |
|---|---|---|---|---|---|---|
| 1 | I strongly consider that media has a negative effect | I strongly believe that television has a negative effect | 'Consider' is not used this way, and 'television' is more precise than 'media' for this topic. | N | N | N |
| 2 | on the long run | in the long run | The fixed expression is 'in the long run'. | Y | Y | Y |
| 3 | are glued to television spending hours together, thereby lose interest | are glued to television for hours on end, and so they lose interest | The run-on clause is awkward, and 'spending hours together' is unnatural; a clearer linking phrase helps. | Y | Y | Y |
| 4 | failing to succeed later in life | and fail to succeed later in life | The list 'score low grades... and fail' should use parallel verb forms. | Y | Y | Y |
| 5 | In other words, spending a considerable amount of time | For example, spending a considerable amount of time | 'In other words' restates an idea, but this sentence gives an example, so 'For example' fits. | Y | Y | Y |
| 6 | cartoon and animated series target young children, and eventually affects their health | cartoon and animated series target young children, and eventually affect their health | The plural subject 'series' needs a plural verb. | Y | Y | Y |
| 7 | at the comfort of their home | in the comfort of their home | The correct preposition with 'comfort' here is 'in'. | Y | Y | Y |
| 8 | thereby managing time efficiently | which allows them to use their time efficiently | 'Thereby' suggests a result that does not follow from staying at home, so the reason is unclear; a clearer clause explains the benefit. | N | Y | Y |

## Essay 217 — label 3.5, predicted 5.0 (task_response 5.0, coherence_cohesion 5.0, lexical_resource 4.5, grammatical_range_accuracy 4.5)

| # | Original | Corrected | Reason | Real error? | Fix correct? | Reason clear? |
|---|---|---|---|---|---|---|
| 1 | Determining the goal of schools is always an interested issue. | Determining the goal of schools is always an interesting issue. | Use the -ing adjective to describe the issue, not the -ed form. | Y | Y | Y |
| 2 | set of people believe that study in schools | some people believe that studying in schools | Use 'some people' instead of 'set of people', and 'studying' after 'in'. | Y | Y | Y |
| 3 | these sources are strongly supporting to their career | these sources strongly support their career | 'Support' is a verb that takes no preposition here, and 'sources' does not fit this meaning. | Y | Y | N |
| 4 | a good residents or excellent workers is only the grounds to benefit a person as individual | being good residents or excellent workers is only the basis for benefiting a person as an individual | The subject is plural or a gerund phrase, so it needs a plural verb form and correct article and noun forms. | Y | Y | N |
| 5 | learning in school can help people proactive their finance plan | learning in school can help people improve their financial planning | 'Proactive' is an adjective, so use the verb 'improve' with the noun 'financial planning'. | Y | Y | Y |
| 6 | each person is knowing what decisions made them better | each person knows which decisions make them better | 'Know' is not used in the continuous form here, and the verb 'make' needs the present tense. | Y | Y | Y |
| 7 | turning the children into good citizens and workers are only a number of benefits | turning children into good citizens and workers is only one of the benefits | The gerund subject takes a singular verb, and 'one of the benefits' expresses the idea correctly. | Y | Y | Y |
| 8 | by observing these information | by observing this information | 'Information' is uncountable, so it cannot be used with 'these'. | Y | Y | Y |

## Essay 69 — label 7.0, predicted 5.5 (task_response 5.5, coherence_cohesion 5.5, lexical_resource 5.5, grammatical_range_accuracy 5.0)

| # | Original | Corrected | Reason | Real error? | Fix correct? | Reason clear? |
|---|---|---|---|---|---|---|
| 1 | it will yield them to get a successful career | it will enable them to achieve a successful career | The verb 'yield' does not fit here; 'enable ... to achieve' is the natural phrasing. | Y | Y | Y |
| 2 | has been always beneficial | has always been beneficial | The adverb 'always' goes between the auxiliary and the main verb, not after 'been'. | Y | Y | Y |
| 3 | One of the main reasons, students currently choose to get the work after secondary education is | One of the main reasons why students currently choose to get work after secondary education is | The clause needs 'why' to link it to 'reasons', and the comma after 'reasons' should be removed. | Y | Y | Y |
| 4 | we will discuss both the views and provide evidence on why it is better | we will discuss both views and explain why it is better | The essay gives reasons rather than evidence, and 'both views' needs no article. | N | Y | Y |
| 5 | is more preferable as it has its own perks | is preferable as it has its own advantages | 'Preferable' is already a comparative idea, so 'more' is redundant, and 'perks' is too informal here. | Y | Y | Y |
| 6 | a specific area of degree is compulsory | a specific degree is compulsory | 'Area of degree' is unnatural; say 'a specific degree' or 'a particular degree'. | Y | Y | Y |
| 7 | to acquire a job in the field of doctor | to become a doctor | 'Doctor' is a person, so it cannot follow 'the field of'; use the verb form instead. | Y | Y | Y |
| 8 | nonetheless, in my perspective to pursue a specialized occupation | nonetheless, in my perspective, to pursue a specialised occupation | The introductory phrase 'in my perspective' needs a comma after it, and 'specialised' is the British spelling used elsewhere in the essay. | Y | Y | Y |
