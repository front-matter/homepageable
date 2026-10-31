<script>
  import Header from '../lib/components/Header.svelte'
  import Footer from '../lib/components/Footer.svelte'
  import PersonCard from '../lib/components/PersonCard.svelte'
  import { martinFenner } from '../lib/people.js'
  import publications from '../lib/publications.json'
</script>

<Header />
<div class="bg-white">
  <div class="mx-auto flex max-w-7xl flex-col space-y-12 px-16 py-12 sm:px-6 lg:px-16">
    <PersonCard person={martinFenner} />
    <section class="space-y-5">
      <h2 class="text-3xl font-extrabold text-green-600">Featured publications</h2>
      <ol class="list-decimal space-y-4 pl-6 text-lg text-gray-500">
        {#each publications as item (item.key)}
          <li>{@html item.html}</li>
        {/each}
      </ol>
    </section>
  </div>
</div>
<Footer />
