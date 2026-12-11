# Generated from the essay text file. To change the words, edit that file
# (essay-draft.txt) and have it re-applied; charts live in charts/interactives.py.
import streamlit as st

from charts.interactives import (
    base_rate_interactive,
    gallup_trend,
    ganna_example,
    nsfg_definitions,
)

st.set_page_config(page_title="How Data and Biology Fail to Prove You're Gay (and why that's a good thing)", layout="centered")

st.title("How Data and Biology Fail to Prove You're Gay (and why that's a good thing)")

st.markdown(
    """
As early as 1950, gay rights activists were using a simple statistic: that 1 in 10 people are gay. It effectively told the general public that queer people were not a fringe group, and that ostracizing them would be a huge loss. But the number itself was built upon a shaky study by Alfred Kinsey, which reported that about 10 percent of the mostly white men he interviewed had been more or less exclusively homosexual for at least three years. Activists simplified this result to say "1 in 10 people," while ignoring the unrepresentative sample. More representative surveys from the 1990s put the share of people who call themselves gay, lesbian, or bisexual at about 3% of men and 1.4% of women, not even close to the 10% number from Kinsey.

The idea that one is "born this way" was also a powerful argument for early queer protest. However, when one says that you're born a certain way, there's a scary assumption attached. With a biological, genetic way of defining homosexuality, the immediate thought is that there may be a way to stop its existence, or at least identify queer people before they can contribute to society.

There has been no such proof of a genetic basis for sexuality, and really there shouldn't be one. In 2019, researchers published the largest genetic study of same-sex sexuality ever done, drawing on nearly half a million people, but still did not find a gay gene. In the past, researchers have looked at brain sizes, faces, even finger lengths to try and find a visible marker of queerness. And despite shaky foundations, these claims make headlines because a physical marker of queerness at birth would make it easy to single queer people out of society. This is *biological essentialism*: the belief that who you are has to be provable in the body. Even when it is used for noble causes, such as the aforementioned 1 in 10 statistic, it's still dangerous when the evidence behind it is shaky. These numbers can easily raise fear for those in power, leading to more people being suspected or outed. Now more than ever, accurate data is crucial, and identifying poorly researched data is even more important. So let's take a closer look, and I'll show you how to spot a weak study for yourself.
"""
)

st.header("How Social Identity Became Biological")

st.markdown(
    """
For most of history, nobody went looking for the gay body, because there wasn't a "gay" person to look for. People committed sinful acts that religions and governments punished, but those acts didn't have an identity tied to them. Michel Foucault put it well: "The sodomite had been a temporary aberration; the homosexual was now a species." The word itself is only a little over 150 years old, having been coined in 1868, but was picked up almost immediately by doctors who were eager to classify a new group of people.

Once there is a *type* of person, there is a reason to ask what causes such a person to exist, and a reason to believe the answer can be found in the body. The philosopher Ian Hacking called this "making up people," the phenomenon where new categories change human behavior. As a label develops, people begin to behave differently to fit in. The definition of a label keeps moving, which alone complicates any attempt to biologically prove an identity's existence. I've seen multiple people change their identity later in life, so if identity is so malleable and socially constructed, what biological basis can even be found?

When Gallup began asking Americans in 2012 whether they personally identify as lesbian, gay, bisexual, or transgender, 3.5% said yes. By 2025, it skyrocketed to about 9%. Humans didn't biologically evolve to be more gay; society just shifted and made people more comfortable using labels and more understanding of what labels mean.
"""
)

gallup_trend()

st.markdown(
    """
By coincidence, that 9% number is close to Kinsey's 1 in 10, and it comes from a far more representative sample. Of course, Kinsey's study was solely done on men, but the statistic was applied to all genders for the protests. While I have been criticizing biological essentialism, the first biological theories of homosexuality were not actually done maliciously. The German physician Magnus Hirschfeld, who was gay himself, argued in the early 1900s that same-sex desire was inborn, a natural variation of humans. This theory was used to argue that homosexuality should not be a crime, so it began as something closer to a plea for mercy instead of a tool for political oppression.

Now, it did not stay that way. Other researchers took the same premise in a darker direction, saying that if it is biological, maybe it is a disability that should be fixed. This has led to an unfortunate trend of dangerous experimentation on queer people. In the 1910s the physiologist Eugen Steinach and a surgeon colleague transplanted testicles into gay men, in hopes of changing their sexuality. It did not work. Decades later, a Danish doctor implanted hormone capsules in men imprisoned at Buchenwald. That did not work either, and at least one of the men died. In the United States, psychiatrists treated homosexuality as a mental illness until 1973, and back then, mental illness treatment included extreme measures like lobotomy and electric shock therapy.

Overall, the belief that gayness is a physical thing with a physical cause has been used both to defend gay people's rights and to harm them.
"""
)

st.header("The Failed, Yet Accepted, Attempts")

st.markdown(
    """
A notable modern version of the search started in 1991 with a neuroscientist named Simon LeVay, who examined the brains of 41 deceased people and reported that a tiny cluster of cells in the hypothalamus was, on average, smaller in gay men than in straight men. It made headlines around the world, despite easy-to-find errors. Every "gay" man in the study had died of AIDS, at a time when the disease was known as the "gay disease," when, in actuality, anybody could contract it. Additionally, nobody could ask the dead how they identified, so for most of the "straight" men, they were simply assumed to be straight. You practically could not have picked out a gay brain from a straight one. LeVay was clear about all of this, but headlines still ran with the idea that gay men could finally be identified biologically.

Two years later, Dean Hamer studied 40 families with two gay brothers and reported that in about 64 percent of the pairs, their orientation lined up with inherited markers on the X chromosome. While merely an early observation, the press ran with this string of chromosomes as evidence of "the gay gene." A 2015 study found hints in the same region, but nothing came close to the press's extreme claim that a gay gene exists.

In 2019, there was a study that should have ended the "gay gene" talk. The team, led by Andrea Ganna, analyzed the DNA of nearly half a million people and found a handful of genetic variants potentially linked to same-sex behavior. However, even a genetic score built from every variant they found explained less than 1 percent of the differences between people. Even with all that genetic information, you couldn't tell who had had a same-sex partner. The authors concluded that the genes could not be used to accurately predict any one person's behavior, and none of the variants were on the X chromosome, where Hamer had looked. In other words, the genetic signals don't line up from one study to the next.

Here is what one of those variants looks like: men with one version (GT) of it reported a same-sex partner 4.0 percent of the time, compared with 3.6 percent of men with the other version (TT).
"""
)

ganna_example()

st.markdown(
    """
Either way, traits that are strongly genetic don't come with a single gene to find. Height, for example, is largely shaped by genetics, yet there is no "tall gene."
"""
)

st.header("The Facial Recognition Study: Why Accuracy Can Be Misleading")

st.markdown(
    """
If genes and brains are too slow and too messy, then maybe a computer can just look at you and figure out your sexuality. In 2017, two Stanford researchers, Michal Kosinski and Yilun Wang, fed more than 35,000 photos from a dating website into a neural network and reported that it could guess men's sexual orientation from a single picture with 81 percent accuracy, while humans scored only 61 percent on the same task, barely better than a coin flip. The study was rightfully seen as a warning about AI and privacy, as such technology being used for surveillance is terrifying. But the headline statistic of 81% accuracy also made people believe that the algorithm had found something real within the face.

There are two problems with that, and neither is particularly complex. The first is what the images actually looked like. Gay and straight users tend to present themselves differently on dating apps because they're appealing to different audiences. Critics found that much of what the system picked up could come from style and posing, which are cultural tells, not facial biology. In my own work with facial recognition data, each picture followed the same formula. They all had the same plain background, facial expression, clothes, and pose. Random photos from a dating website will never be able to follow that same standard.

The second problem is subtler, but even more important, because it applies to any test of this kind. It has to do with the base rate, which is how common the thing you're looking for is to begin with. Let's assume the algorithm really was correct 81 percent of the time. Well, in a big federal health survey, only about 4 percent of American men said they were gay or bisexual, and that is the base rate here. Below, you will be able to run the test on 1,000 men or women. If you follow the study's methodology and results (Men, 1 Photo, Identify as gay, lesbian or bisexual), it will correctly flag 32 of the 39 gay or bisexual men, pretty good, right? Well, it also wrongly flags 183 of the 961 straight men, because 81% accuracy still leaves a bunch of false positives. On average, when the computer says someone is gay, it is wrong more than four times out of five. Even if we use the system's guesses across five pictures of the same person, it only raises its accuracy to 91 percent for men (83 percent for women), and the problem doesn't go away.
"""
)

base_rate_interactive()

st.markdown(
    """
This is the base-rate problem, and it is why a test that sounds impressive can be close to useless in practice. When the thing you are looking for is rare, even a small error rate floods the real results with false positives. False positives are especially important when it comes to identifying marginalized groups, as misfires can lead to people being wrongly outed, in a world where being gay can get you fired, disowned, or even arrested in some places.
"""
)

st.header("The Bad Data Survival Guide")

st.markdown(
    """
If you want a bit of a survival guide to bad data, you have to notice how the previous studies all go wrong in the same three ways.

**First, they mistake differences between groups for a way to tell people apart.** Imagine two crowds whose average heights differ by an inch. While there is a measurable difference that would show up in a study's findings, it would also be useless for guessing the height of anyone you meet, because the crowds always have overlap regardless of averages. For example, women are on average shorter than men, but men have more than likely met a woman who is taller than them. Nearly every positive result in this field is that kind of finding: a small shift in an average, which a news publication takes to be a breakout finding.

**Second, they all study whoever is easiest to find.** LeVay's gay subjects were all men who had died of AIDS at only a handful of hospitals in New York and California during a specific epidemic. The face study was also flawed because it chose the most public set of images without any standardization. Each of these samples is lopsided in ways that make it a poor stand-in for all gay people. This is actually such a common pitfall when collecting data, that it is known as WEIRD (Western, Educated, Industrialized, Rich, and Democratic). The most common group of people willing to take surveys and participate in studies are those who fall under WEIRD. In every study I've read, the authors describe what their participant demographics were, so spotting a lopsided sample should only take a bit of reading. Even the 2019 genetic study admits it only studied people of European ancestry from a few Western countries.

**Third, and most relevant to Gender and Sexuality Studies, nobody seems to agree on what makes someone queer.** In 1948, Alfred Kinsey asked thousands of Americans about their lives and found people scattered along a spectrum, research which produced the now-famous Kinsey Scale of sexuality. Later surveys found that attraction, behavior, and identity are three different categories that often fail to line up. A man can be attracted to other men, primarily date women, but still call himself straight in a survey. Scientists have to pick one of these (attraction, behavior, identity) to define their group before they can look for a physical marker, and no matter which they choose, they'll get a different answer.

Here is what that looks like in a large federal survey of American adults; notice the lack of consistency between groupings:
"""
)

nsfg_definitions()

st.markdown(
    """
The biologist Anne Fausto-Sterling has made a similar point about one's sex. Nature gives us a messy range of bodies, and people decide where to draw the lines immediately upon birth. The idea that you were assigned your sex has become an identity in itself. The search for a gay marker assumes the line is solid, but it's an even blurrier line than sex.
"""
)

st.header("The Born This Way Trap")

st.markdown(
    """
So, why does the idea of biological essentialism keep its grip on society? Well, for those of us who identify as LGBTQIA+, it could feel like a shortcut to acceptance. If being gay is not a choice and is instead natural, you're more likely to accept your attraction. Additionally, surveys have found that people who believe sexuality is inborn tend to be more supportive of gay rights, and courts have long treated an "immutable" trait as a reason to protect groups from discrimination. It's not only personally useful, but also politically important.

But if our rights depend on being "born this way," then they depend on science, and the research is not going to deliver. At the same time, if a faulty number is exposed, the cause it was built to protect is left exposed as well, a dilemma that seems unsolvable. Eve Sedgwick pointed out, back in the early 1990s, that biological explanations of homosexuality can feed a medical dream of preventing gay people from existing, and would immediately be put into effect. She's completely right. Parents, insurers, and governments could find uses for this finding, and they would not all be kind. The strongest case for queer people has never needed a study, as we don't ask people to prove their faith is genetic before the law protects it. People shouldn't need a lab result to prove they deserve to love and live honestly, but biological essentialism will keep trying to push answers where there aren't any.
"""
)

st.divider()

st.header("Works consulted")

st.markdown(
    """
**Research and data**

- Agüera y Arcas, B., Mitchell, M., & Todorov, A. (2018, January). Do algorithms reveal sexual orientation or just expose our stereotypes? *Medium*. https://medium.com/@blaisea/do-algorithms-reveal-sexual-orientation-or-just-expose-our-stereotypes-d998fafdf477
- Copen, C. E., Chandra, A., & Febo-Vazquez, I. (2016). Sexual behavior, sexual attraction, and sexual orientation among adults aged 18-44 in the United States: Data from the 2011-2013 National Survey of Family Growth. *National Health Statistics Reports, 88*. National Center for Health Statistics. https://www.cdc.gov/nchs/data/nhsr/nhsr088.pdf
- Espeland, W., & Michaels, S. (2024). How quantification shapes relations of visibility: The case of 10% and the construction of gay identities in the U.S., 1948-1994. *Statistique et société, 12*(3). https://doi.org/10.4000/13pbg
- Ganna, A., Verweij, K. J. H., Nivard, M. G., Maier, R., Wedow, R., Busch, A. S., Abdellaoui, A., Guo, S., Sathirapongsasuti, J. F., 23andMe Research Team, Lichtenstein, P., Lundström, S., Långström, N., Auton, A., Harris, K. M., Beecham, G. W., Martin, E. R., Sanders, A. R., Perry, J. R. B., . . . Zietsch, B. P. (2019). Large-scale GWAS reveals insights into the genetic architecture of same-sex sexual behavior. *Science, 365*(6456), eaat7693. https://doi.org/10.1126/science.aat7693
- Gates, G. J. (2017, January 11). In U.S., more adults identifying as LGBT. *Gallup*. https://news.gallup.com/poll/201731/lgbt-identification-rises.aspx
- Haider-Markel, D. P., & Joslyn, M. R. (2008). Beliefs about the origins of homosexuality and support for gay rights: An empirical test of attribution theory. *Public Opinion Quarterly, 72*(2), 291-310. https://doi.org/10.1093/poq/nfn015
- Hamer, D. H., Hu, S., Magnuson, V. L., Hu, N., & Pattatucci, A. M. (1993). A linkage between DNA markers on the X chromosome and male sexual orientation. *Science, 261*(5119), 321-327. https://doi.org/10.1126/science.8332896
- Henrich, J., Heine, S. J., & Norenzayan, A. (2010). The weirdest people in the world? *Behavioral and Brain Sciences, 33*(2-3), 61-83. https://doi.org/10.1017/S0140525X0999152X
- Jones, J. M. (2021, February 24). LGBT identification rises to 5.6% in latest U.S. estimate. *Gallup*. https://news.gallup.com/poll/329708/lgbt-identification-rises-latest-estimate.aspx
- Jones, J. M. (2022, February 17). LGBT identification in U.S. ticks up to 7.1%. *Gallup*. https://news.gallup.com/poll/389792/lgbt-identification-ticks-up.aspx
- Jones, J. M. (2024, March 13). LGBTQ+ identification in U.S. now at 7.6%. *Gallup*. https://news.gallup.com/poll/611864/lgbtq-identification.aspx
- Jones, J. M. (2025, February 20). LGBTQ+ identification in U.S. rises to 9.3%. *Gallup*. https://news.gallup.com/poll/656708/lgbtq-identification-rises.aspx
- Jones, J. M. (2026, February 16). LGBTQ+ identification holds at 9% in U.S. *Gallup*. https://news.gallup.com/poll/702206/lgbtq-identification-holds.aspx
- Kinsey, A. C., Pomeroy, W. B., & Martin, C. E. (1948). *Sexual behavior in the human male*. W. B. Saunders.
- Laumann, E. O., Gagnon, J. H., Michael, R. T., & Michaels, S. (1994). *The social organization of sexuality: Sexual practices in the United States*. University of Chicago Press.
- LeVay, S. (1991). A difference in hypothalamic structure between heterosexual and homosexual men. *Science, 253*(5023), 1034-1037.
- Newport, F. (2018, May 22). In U.S., estimate of LGBT population rises to 4.5%. *Gallup*. https://news.gallup.com/poll/234863/estimate-lgbt-population-rises.aspx
- Sanders, A. R., Martin, E. R., Beecham, G. W., Guo, S., Dawood, K., Rieger, G., Badner, J. A., Gershon, E. S., Krishnappa, R. S., Kolundzija, A. B., Duan, J., Gejman, P. V., & Bailey, J. M. (2015). Genome-wide scan demonstrates significant linkage for male sexual orientation. *Psychological Medicine, 45*(7), 1379-1388.
- Wang, Y., & Kosinski, M. (2018). Deep neural networks are more accurate than humans at detecting sexual orientation from facial images. *Journal of Personality and Social Psychology, 114*(2), 246-257. https://doi.org/10.1037/pspa0000098

**Theory and history**

- Bayer, R. (1981). *Homosexuality and American psychiatry: The politics of diagnosis*. Basic Books.
- Dose, R. (2014). *Magnus Hirschfeld: The origins of the gay liberation movement* (E. H. Willis, Trans.). Monthly Review Press.
- Fausto-Sterling, A. (2000). *Sexing the body: Gender politics and the construction of sexuality*. Basic Books.
- Féray, J.-C., & Herzer, M. (1990). Homosexual studies and politics in the 19th century: Karl Maria Kertbeny. *Journal of Homosexuality, 19*(1), 23-47.
- Foucault, M. (1978). *The history of sexuality, Volume 1: An introduction* (R. Hurley, Trans.). Pantheon Books. (Original work published 1976)
- Grau, G. (Ed.). (1995). *Hidden Holocaust? Gay and lesbian persecution in Germany 1933-45* (P. Camiller, Trans.). Cassell.
- Hacking, I. (1986). Making up people. In T. C. Heller, M. Sosna, & D. E. Wellbery (Eds.), *Reconstructing individualism: Autonomy, individuality, and the self in Western thought* (pp. 222-236). Stanford University Press.
- Halley, J. E. (1994). Sexual orientation and the politics of biology: A critique of the argument from immutability. *Stanford Law Review, 46*(3), 503-568.
- Röll, W. (1996). Homosexual inmates in the Buchenwald concentration camp. *Journal of Homosexuality, 31*(4). https://doi.org/10.1300/J082v31n04_01
- Sedgwick, E. K. (1991). How to bring your kids up gay. *Social Text, 29*, 18-27.
- Sengoopta, C. (2006). *The most secret quintessence of life: Sex, glands, and hormones, 1850-1950*. University of Chicago Press.
"""
)
