<script>
  const inveniordm = '/images/inveniordm.png'
  const cloud = '/images/cloud.png'
</script>

<div class="overflow-hidden bg-gray-50 py-12">
  <div class="relative mx-auto max-w-xl px-4 sm:px-6 lg:max-w-7xl lg:px-8">
    <div class="relative">
      <h2 class="text-center text-3xl font-extrabold tracking-tight text-gray-900 sm:text-4xl">
        Introducing Front Matter
      </h2>
      <p class="mx-auto mt-4 max-w-3xl text-center text-xl text-gray-500">
        Front Matter offers software development and hosting for the scholarly community.
      </p>
    </div>

    <div class="relative mt-12 sm:mt-16 lg:mt-24">
      <div class="lg:grid lg:grid-flow-row-dense lg:grid-cols-2 lg:items-center lg:gap-8">
        <div class="lg:col-start-2">
          <h3 id="software_development" class="text-2xl font-extrabold tracking-tight text-gray-900 sm:text-3xl">
            Software Development
          </h3>
          <p class="mt-3 text-lg text-gray-500">
            Front Matter offers software development contract work with a focus on the repository platform
            <a href="https://inveniosoftware.org/products/rdm/" target="_blank" class="font-bold text-green-600" rel="noopener noreferrer">
              InvenioRDM
            </a>, persistent identifiers, and metadata.
          </p>
          <p class="mt-3 text-lg text-gray-500">
            Front Matter prefers open source software and develops software written
            in Python, JavaScript, and Rust. Front Matter can help with the following tasks:
          </p>

          <dl class="mt-10 space-y-10">
            <div class="relative">
              <dt>
                <div class="absolute flex h-12 w-12 items-center justify-center rounded-md bg-green-600 text-white">
                  <i class="fa-solid fa-chart-line"></i>
                </div>
                <p class="mx-16 mb-0 text-xl font-medium leading-6 text-gray-900">DOI Registration</p>
              </dt>
              <dd class="ml-16 mt-1 text-base text-gray-500">
                Help with integrating DOI registration with Crossref and/or DataCite into existing or new journal and/or repository platforms.
              </dd>
            </div>

            <div class="relative">
              <dt>
                <div class="absolute flex h-12 w-12 items-center justify-center rounded-md bg-green-600 text-white">
                  <i class="fa-solid fa-magnifying-glass"></i>
                </div>
                <p class="mx-16 mb-0 text-xl font-medium leading-6 text-gray-900">Research Information</p>
              </dt>
              <dd class="ml-16 mt-1 text-base text-gray-500">
                Help with collecting and storing the publications of the staff and students of an institution using open scholarly infrastructures such as ORCID, ROR, Crossref, DataCite, and OpenAlex.
              </dd>
            </div>

            <div class="relative">
              <dt>
                <div class="absolute flex h-12 w-12 items-center justify-center rounded-md bg-green-600 text-white">
                  <i class="fa-solid fa-database"></i>
                </div>
                <p class="mx-16 mb-0 text-xl font-medium leading-6 text-gray-900">Custom Metadata</p>
              </dt>
              <dd class="ml-16 mt-1 text-base text-gray-500">
                Help with adding support for domain-specific metadata, and mapping to other metadata standards, including
                <a href="https://commonmeta.org/" target="_blank" class="font-bold text-green-600" rel="noopener noreferrer">
                  Commonmeta
                </a> developed by Front Matter.
              </dd>
            </div>
          </dl>
        </div>

        <div class="relative mt-10 -mx-4 lg:col-start-1 lg:mt-0">
          <img class="relative mx-auto mr-16 shadow-md" src={inveniordm} alt="inveniordm" />
        </div>
      </div>

      <div class="relative mt-12 lg:mt-24 lg:grid lg:grid-cols-2 lg:items-center lg:gap-8">
        <div class="relative">
          <h3 id="hosting" class="text-2xl font-extrabold tracking-tight text-gray-900 sm:text-3xl">
            Hosting
          </h3>
          <p class="mr-16 mt-3 text-lg text-gray-500">
            Front Matter helps with setting up and maintaining scholarly infrastructure, in particular the InvenioRDM research data management platform.
          </p>
          <p class="mr-16 mt-3 text-lg text-gray-500">
            Front Matter prefers self-hosting over large cloud providers,
            and works with <a href="https://www.hetzner.com/" class="text-green-600" target="_blank" rel="noopener noreferrer">Hetzner</a> and <a href="https://coolify.io/" class="text-green-600" target="_blank" rel="noopener noreferrer">Coolify</a>.
          </p>
        </div>

        <div class="relative mt-10 -mx-4 lg:mt-0" aria-hidden="true">
          <img class="relative mx-auto mt-16 shadow-md" src={cloud} alt="Cloud" />
        </div>
      </div>
    </div>
  </div>
</div>
