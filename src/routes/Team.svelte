<script>
  import Header from '../lib/components/Header.svelte'
  import Footer from '../lib/components/Footer.svelte'
  import PersonCard from '../lib/components/PersonCard.svelte'
  import { martinFenner } from '../lib/people.js'

  const people = [martinFenner]
</script>

<div class="flex min-h-screen flex-col">
  <Header />
  <div class="flex-1 bg-white">
    <div class="mx-auto flex max-w-7xl flex-col px-16 py-12 sm:px-6 lg:px-16">
      <div class="space-y-12 lg:grid lg:gap-8 lg:space-y-0">
        <div class="space-y-5 sm:space-y-4">
          <h2 class="text-3xl font-extrabold text-green-600">Team</h2>
        </div>
        <div class="lg:col-span-2">
          <ul class="space-y-12 sm:-mt-8 sm:space-y-0 sm:divide-y sm:divide-gray-200 lg:gap-x-8 lg:space-y-0">
            {#each people as person}
              <li class="list-none sm:py-8">
                <PersonCard {person} compact />
              </li>
            {/each}
          </ul>
        </div>
      </div>
    </div>
  </div>
  <Footer />
</div>
