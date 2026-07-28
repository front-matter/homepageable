<script>
  import Header from '../lib/components/Header.svelte'
  import Footer from '../lib/components/Footer.svelte'

  const people = [
    {
      name: 'Martin Fenner',
      role: 'Founder',
      emailUrl: 'mailto:martin@front-matter.de',
      imageUrl: '/images/mfenner.png',
      bio: 'Martin was Technical Director of the DOI registration agency DataCite from August 2015 to July 2021, and technical lead for the article-level metrics project at Open Access publisher PLOS from May 2012 until July 2015. He was founding member of the Open Researcher and Contributor Identifier (ORCID) board from 2010 to 2012. Martin has studied Medicine at the Free University Berlin and is board-certified in internal medicine and oncology. Martin has more than 20 years of experience in software development (PHP, Ruby, Python, Javascript, Go and Rust) and in running scholarly infrastructure at scale.',
      mastodonUrl: 'https://hachyderm.io/@mfenner',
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
                      <p class="text-gray-500">{person.bio}</p>
                    </div>
                    <ul class="mt-1 flex list-none space-x-5">
                      <li><a href={person.emailUrl} class="border-b-0 text-gray-500 hover:text-gray-400"><span class="sr-only">Email</span><i class="fa-solid fa-envelope"></i></a></li>
                      <li><a href={person.mastodonUrl} class="border-b-0 text-gray-500 hover:text-gray-400"><span class="sr-only">Mastodon</span><i class="fa-brands fa-mastodon"></i></a></li>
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
