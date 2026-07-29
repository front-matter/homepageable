<script>
  import Header from '../lib/components/Header.svelte'
  import Footer from '../lib/components/Footer.svelte'

  const people = [
    {
      name: 'Martin Fenner',
      role: 'Founder',
      emailUrl: 'mailto:martin@front-matter.de',
      orcidUrl: 'https://orcid.org/0000-0003-1419-2405',
      imageUrl: '/images/mfenner.png',
      bio: "Martin Fenner is the Founder of Front Matter, an organization that provides custom software development and hosting for the open source InvenioRDM repository software. He launched the science blog archive Rogue Scholar using InvenioRDM as a backend in April 2023. He started the metadata standard for scholarly metadata Commonmeta in March 2024. <br />Martin was the Technical Director of the DOI registration agency DataCite from 2015 until July 2021. Martin helped launch and maintain the infrastructure for the Research Organization Registry (ROR) from 2018 until 2021. From 2012 to 2015 he was the technical lead for the PLOS Article-Level Metrics project. He was an inaugural board member of the ORCID board from 2010 to 2012. <br />Martin has a medical degree from the Free University of Berlin and is a Board-certified medical oncologist.",
      mastodonUrl: 'https://hachyderm.io/@mfenner',
      blueskyUrl: 'https://bsky.app/profile/mfenner.bsky.social',
      codebergUrl: 'https://codeberg.org/mfenner',
      githubUrl: 'https://github.com/mfenner',
      linkedinUrl: 'https://www.linkedin.com/in/mfenner'
    }
  ]
</script>

<Header />
<div class="bg-white">
  <div class="mx-auto flex max-w-7xl flex-col px-16 py-12 sm:px-6 lg:px-16">
    <div class="space-y-12 lg:grid lg:gap-8 lg:space-y-0">
      <div class="space-y-5 sm:space-y-4">
        <h2 class="text-3xl font-extrabold text-green-600">Team</h2>
      </div>
      <div class="lg:col-span-2">
        <ul class="space-y-12 sm:-mt-8 sm:space-y-0 sm:divide-y sm:divide-gray-200 lg:gap-x-8 lg:space-y-0">
          {#each people as person}
            <li class="list-none sm:py-8">
              <div class="space-y-4 sm:grid sm:grid-cols-3 sm:items-start sm:gap-6 sm:space-y-0">
                <div class="sm:aspect-w-2 sm:aspect-h-2">
                  <img class="rounded-lg object-cover shadow-lg" src={person.imageUrl} alt={person.name} />
                </div>
                <div class="sm:col-span-2">
                  <div class="space-y-4">
                    <div class="space-y-1 text-lg font-medium leading-6">
                      <h3>{person.name}</h3>
                      <p class="font-sans text-green-600">{person.role}</p>
                    </div>
                    <div class="text-lg">
                      <p class="text-gray-500">{@html person.bio}</p>
                    </div>
                    <ul class="mt-1 flex list-none space-x-5">
                      <li><a href={person.emailUrl} class="border-b-0 text-gray-500 hover:text-gray-400"><span class="sr-only">Email</span><i class="fa-solid fa-envelope"></i></a></li>
                      <li><a href={person.orcidUrl} class="border-b-0 text-gray-500 hover:text-gray-400"><span class="sr-only">ORCID</span><i class="fa-brands fa-orcid"></i></a></li>
                      <li><a href={person.mastodonUrl} class="border-b-0 text-gray-500 hover:text-gray-400"><span class="sr-only">Mastodon</span><i class="fa-brands fa-mastodon"></i></a></li>
                      <li><a href={person.blueskyUrl} class="border-b-0 text-gray-500 hover:text-gray-400"><span class="sr-only">Bluesky</span><i class="fa-brands fa-bluesky"></i></a></li>
                      <li><a href={person.codebergUrl} class="border-b-0 text-gray-500 hover:text-gray-400"><span class="sr-only">Codeberg</span><i class="fa-brands fa-codeberg"></i></a></li>
                      <li><a href={person.githubUrl} class="border-b-0 text-gray-500 hover:text-gray-400"><span class="sr-only">GitHub</span><i class="fa-brands fa-github"></i></a></li>
                      <li><a href={person.linkedinUrl} class="border-b-0 text-gray-400 hover:text-gray-500"><span class="sr-only">LinkedIn</span><i class="fa-brands fa-linkedin"></i></a></li>
                    </ul>
                  </div>
                </div>
              </div>
            </li>
          {/each}
        </ul>
      </div>
    </div>
  </div>
</div>
<Footer />
