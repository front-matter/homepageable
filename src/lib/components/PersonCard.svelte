<script>
  export let person
  export let compact = false
</script>

<div class="space-y-4 sm:grid sm:items-start sm:gap-6 sm:space-y-0 {compact ? 'sm:grid-cols-[150px_1fr]' : 'sm:grid-cols-3'}">
  <div class="sm:aspect-w-2 sm:aspect-h-2">
    <img class="rounded-lg object-cover shadow-lg {compact ? 'h-[150px] w-[150px]' : ''}" src={person.imageUrl} alt={person.name} />
  </div>
  <div class={compact ? '' : 'sm:col-span-2'}>
    <div class="space-y-4">
      <div class="space-y-1 text-lg font-medium leading-6">
        <h3>{person.name}</h3>
        {#if compact}
          <p class="font-sans text-green-600">{person.role}</p>
        {/if}
      </div>
      <div class="text-lg">
        {#if compact}
          <a href={person.profileUrl} class="border-b-0 text-green-600 hover:text-green-500">View profile</a>
        {:else}
          <p class="text-gray-500">{@html person.bio}</p>
          <a href="/team" class="mt-4 block border-b-0 text-green-600 hover:text-green-500">View team</a>
        {/if}
      </div>
      <ul class="mt-1 flex list-none space-x-5">
        <li><a href={person.emailUrl} class="border-b-0 text-gray-500 hover:text-gray-400"><span class="sr-only">Email</span><i class="fa-solid fa-envelope"></i></a></li>
        <li><a href={person.orcidUrl} class="border-b-0 text-gray-500 hover:text-gray-400"><span class="sr-only">ORCID</span><i class="fa-brands fa-orcid"></i></a></li>
        {#if !compact}
          <li><a href={person.mastodonUrl} class="border-b-0 text-gray-500 hover:text-gray-400"><span class="sr-only">Mastodon</span><i class="fa-brands fa-mastodon"></i></a></li>
          <li><a href={person.blueskyUrl} class="border-b-0 text-gray-500 hover:text-gray-400"><span class="sr-only">Bluesky</span><i class="fa-brands fa-bluesky"></i></a></li>
          <li><a href={person.codebergUrl} class="border-b-0 text-gray-500 hover:text-gray-400"><span class="sr-only">Codeberg</span><i class="fa-brands fa-codeberg"></i></a></li>
          <li><a href={person.githubUrl} class="border-b-0 text-gray-500 hover:text-gray-400"><span class="sr-only">GitHub</span><i class="fa-brands fa-github"></i></a></li>
          <li><a href={person.linkedinUrl} class="border-b-0 text-gray-400 hover:text-gray-500"><span class="sr-only">LinkedIn</span><i class="fa-brands fa-linkedin"></i></a></li>
        {/if}
      </ul>
    </div>
  </div>
</div>
