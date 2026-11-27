html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Saha Corporation | Full-Stack Web Developer</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <style>
    html {
      scroll-behavior: smooth;
    }
  </style>
</head>
<body class="bg-white text-slate-900 antialiased selection:bg-red-600 selection:text-white">

  <!-- Sticky Header -->
  <header class="sticky top-0 z-50 border-b border-slate-200 bg-white/95 backdrop-blur">
    <div class="mx-auto flex max-w-6xl items-center justify-between px-4 py-4 sm:px-6">
      <a href="#" class="text-lg font-extrabold tracking-tight text-blue-950 sm:text-xl">
        Saha Corporation<span class="text-red-600">.</span>
      </a>
      <nav class="hidden items-center gap-7 text-sm font-medium text-slate-700 md:flex">
        <a href="#stack" class="transition hover:text-blue-700">Tech Stack</a>
        <a href="#projects" class="transition hover:text-blue-700">Projects</a>
        <a href="#workflow" class="transition hover:text-blue-700">AI Workflow</a>
        <a href="#contact" class="transition hover:text-blue-700">Contact</a>
      </nav>
      <a
        href="#contact"
        class="rounded-lg bg-red-600 px-4 py-2 text-xs font-semibold text-white shadow-sm transition hover:bg-red-700 sm:text-sm"
      >
        Hire Me
      </a>
    </div>
  </header>

  <!-- Hero Section -->
  <section class="border-b border-slate-100 bg-gradient-to-b from-blue-50/80 via-white to-white py-16 sm:py-24">
    <div class="mx-auto max-w-6xl px-4 sm:px-6">
      <div class="inline-flex items-center gap-2 rounded-full border border-blue-200 bg-blue-50 px-3.5 py-1 text-xs font-semibold text-blue-800">
        <span class="h-2 w-2 rounded-full bg-red-600"></span>
        Full-Stack Web Developer • Custom Code & AI-Assisted
      </div>

      <h1 class="mt-5 max-w-4xl text-3xl font-extrabold leading-tight tracking-tight text-slate-950 sm:text-5xl">
        Building Fast, Scalable &
        <span class="text-blue-700">AI-Powered</span>
        <span class="text-red-600">Web Applications</span>
      </h1>

      <p class="mt-5 max-w-3xl text-sm leading-relaxed text-slate-600 sm:text-lg">
        I engineer responsive frontends, reliable APIs, cloud databases, and production deployments using HTML5, CSS3, JavaScript, TypeScript, React, Next.js, Angular, Tailwind CSS, Bootstrap, Node.js, Express, MySQL, Supabase, Firebase, GitHub, Vercel, Netlify, Hostinger, and Amazon Web Services (AWS).
      </p>

      <div class="mt-8 flex flex-wrap gap-3.5">
        <a
          href="#projects"
          class="rounded-lg bg-blue-700 px-6 py-3 text-sm font-semibold text-white shadow-sm transition hover:bg-blue-800"
        >
          View Projects
        </a>
        <a
          href="#contact"
          class="rounded-lg border-2 border-red-600 bg-white px-6 py-3 text-sm font-semibold text-red-600 transition hover:bg-red-600 hover:text-white"
        >
          Start a Project
        </a>
      </div>
    </div>
  </section>

  <!-- Tech Stack Section -->
  <section id="stack" class="py-16 sm:py-20">
    <div class="mx-auto max-w-6xl px-4 sm:px-6">
      <div class="max-w-2xl">
        <p class="text-xs font-bold uppercase tracking-widest text-red-600">
          Technical Capabilities
        </p>
        <h2 class="mt-2 text-2xl font-bold text-blue-950 sm:text-3xl">
          Tools & Technologies
        </h2>
        <p class="mt-2 text-sm text-slate-600 sm:text-base">
          Structured for clean architecture, high performance, and scalable production delivery.
        </p>
      </div>

      <div class="mt-10 grid gap-6 md:grid-cols-2">
        <!-- Frontend -->
        <div class="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
          <div class="flex items-center justify-between">
            <h3 class="text-lg font-bold text-blue-800">Frontend & UI</h3>
            <span class="rounded bg-blue-50 px-2.5 py-0.5 text-xs font-semibold text-blue-700">Core UI</span>
          </div>
          <div class="mt-4 flex flex-wrap gap-2">
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">HTML5</span>
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">CSS3</span>
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">JavaScript</span>
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">TypeScript</span>
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">React</span>
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">Next.js</span>
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">Angular</span>
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">Tailwind CSS</span>
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">Bootstrap</span>
          </div>
        </div>

        <!-- Backend & Databases -->
        <div class="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
          <div class="flex items-center justify-between">
            <h3 class="text-lg font-bold text-blue-800">Backend & Databases</h3>
            <span class="rounded bg-blue-50 px-2.5 py-0.5 text-xs font-semibold text-blue-700">Data & APIs</span>
          </div>
          <div class="mt-4 flex flex-wrap gap-2">
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">Node.js</span>
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">Express.js</span>
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">MySQL</span>
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">Supabase</span>
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">Firebase</span>
          </div>
        </div>

        <!-- Version Control & Cloud Deployment -->
        <div class="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
          <div class="flex items-center justify-between">
            <h3 class="text-lg font-bold text-blue-800">Version Control & Hosting</h3>
            <span class="rounded bg-blue-50 px-2.5 py-0.5 text-xs font-semibold text-blue-700">Cloud & Git</span>
          </div>
          <div class="mt-4 flex flex-wrap gap-2">
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">Git</span>
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">GitHub</span>
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">Vercel</span>
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">Netlify</span>
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">Hostinger</span>
            <span class="rounded-md border border-blue-100 bg-blue-50/70 px-3 py-1 text-xs font-semibold text-slate-800">Amazon Web Services (AWS)</span>
          </div>
        </div>

        <!-- AI Tools -->
        <div class="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
          <div class="flex items-center justify-between">
            <h3 class="text-lg font-bold text-blue-800">AI Development Workflow</h3>
            <span class="rounded bg-red-50 px-2.5 py-0.5 text-xs font-semibold text-red-600">AI Speed</span>
          </div>
          <div class="mt-4 flex flex-wrap gap-2">
            <span class="rounded-md border border-red-100 bg-red-50/70 px-3 py-1 text-xs font-semibold text-red-700">ChatGPT</span>
            <span class="rounded-md border border-red-100 bg-red-50/70 px-3 py-1 text-xs font-semibold text-red-700">Gemini</span>
            <span class="rounded-md border border-red-100 bg-red-50/70 px-3 py-1 text-xs font-semibold text-red-700">Claude</span>
            <span class="rounded-md border border-red-100 bg-red-50/70 px-3 py-1 text-xs font-semibold text-red-700">DeepSeek</span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- Featured Projects -->
  <section id="projects" class="border-y border-slate-200 bg-slate-50 py-16 sm:py-20">
    <div class="mx-auto max-w-6xl px-4 sm:px-6">
      <div class="max-w-2xl">
        <p class="text-xs font-bold uppercase tracking-widest text-blue-700">
          Selected Work
        </p>
        <h2 class="mt-2 text-2xl font-bold text-slate-950 sm:text-3xl">
          Live Web Projects
        </h2>
        <p class="mt-2 text-sm text-slate-600 sm:text-base">
          Real-world applications built and deployed for responsive performance and usability.
        </p>
      </div>

      <div class="mt-10 grid gap-7 md:grid-cols-3">
        <!-- Project 1 -->
        <article class="flex flex-col justify-between rounded-2xl border border-slate-200 bg-white p-6 shadow-sm transition hover:-translate-y-0.5 hover:border-blue-300">
          <div>
            <span class="inline-block rounded-md bg-red-50 px-2.5 py-1 text-xs font-semibold text-red-600">
              News & Media Portal
            </span>
            <h3 class="mt-3.5 text-xl font-bold text-blue-950">Saha News</h3>
            <p class="mt-2.5 text-sm leading-relaxed text-slate-600">
              Responsive bilingual news portal built with structured categories, clean navigation, database integration, and ad monetization support.
            </p>
            <div class="mt-4 flex flex-wrap gap-1.5">
              <span class="rounded bg-blue-50 px-2.5 py-0.5 text-xs font-medium text-blue-800">Next.js</span>
              <span class="rounded bg-blue-50 px-2.5 py-0.5 text-xs font-medium text-blue-800">React</span>
              <span class="rounded bg-blue-50 px-2.5 py-0.5 text-xs font-medium text-blue-800">Tailwind CSS</span>
            </div>
          </div>
          <div class="mt-6 border-t border-slate-100 pt-4">
            <a
              href="https://saha-news.vercel.app/"
              target="_blank"
              rel="noopener noreferrer"
              class="inline-flex items-center gap-1 text-sm font-semibold text-blue-700 transition hover:text-red-600"
            >
              Visit Live Project <span aria-hidden="true">→</span>
            </a>
          </div>
        </article>

        <!-- Project 2 -->
        <article class="flex flex-col justify-between rounded-2xl border border-slate-200 bg-white p-6 shadow-sm transition hover:-translate-y-0.5 hover:border-blue-300">
          <div>
            <span class="inline-block rounded-md bg-red-50 px-2.5 py-1 text-xs font-semibold text-red-600">
              Business & Storefront
            </span>
            <h3 class="mt-3.5 text-xl font-bold text-blue-950">Saha Sweet</h3>
            <p class="mt-2.5 text-sm leading-relaxed text-slate-600">
              Modern storefront and business web app designed for smooth product browsing, mobile-first layout, and strong user engagement.
            </p>
            <div class="mt-4 flex flex-wrap gap-1.5">
              <span class="rounded bg-blue-50 px-2.5 py-0.5 text-xs font-medium text-blue-800">React</span>
              <span class="rounded bg-blue-50 px-2.5 py-0.5 text-xs font-medium text-blue-800">JavaScript</span>
              <span class="rounded bg-blue-50 px-2.5 py-0.5 text-xs font-medium text-blue-800">Tailwind CSS</span>
            </div>
          </div>
          <div class="mt-6 border-t border-slate-100 pt-4">
            <a
              href="https://saha-sweet.netlify.app/"
              target="_blank"
              rel="noopener noreferrer"
              class="inline-flex items-center gap-1 text-sm font-semibold text-blue-700 transition hover:text-red-600"
            >
              Visit Live Project <span aria-hidden="true">→</span>
            </a>
          </div>
        </article>

        <!-- Project 3 -->
        <article class="flex flex-col justify-between rounded-2xl border border-slate-200 bg-white p-6 shadow-sm transition hover:-translate-y-0.5 hover:border-blue-300">
          <div>
            <span class="inline-block rounded-md bg-red-50 px-2.5 py-1 text-xs font-semibold text-red-600">
              Admission & Utility Portal
            </span>
            <h3 class="mt-3.5 text-xl font-bold text-blue-950">Shawon Admission</h3>
            <p class="mt-2.5 text-sm leading-relaxed text-slate-600">
              Student admission and academic utility platform with authentication, structured data tables, and real-time updates.
            </p>
            <div class="mt-4 flex flex-wrap gap-1.5">
              <span class="rounded bg-blue-50 px-2.5 py-0.5 text-xs font-medium text-blue-800">Next.js</span>
              <span class="rounded bg-blue-50 px-2.5 py-0.5 text-xs font-medium text-blue-800">Node.js</span>
              <span class="rounded bg-blue-50 px-2.5 py-0.5 text-xs font-medium text-blue-800">Firebase</span>
            </div>
          </div>
          <div class="mt-6 border-t border-slate-100 pt-4">
            <a
              href="https://shawonadmission.vercel.app/"
              target="_blank"
              rel="noopener noreferrer"
              class="inline-flex items-center gap-1 text-sm font-semibold text-blue-700 transition hover:text-red-600"
            >
              Visit Live Project <span aria-hidden="true">→</span>
            </a>
          </div>
        </article>
      </div>
    </div>
  </section>

  <!-- AI Workflow Banner -->
  <section id="workflow" class="py-16 sm:py-20">
    <div class="mx-auto max-w-6xl px-4 sm:px-6">
      <div class="rounded-2xl bg-blue-950 p-8 text-white shadow-md sm:p-12">
        <span class="inline-block rounded-md bg-red-600 px-3 py-1 text-xs font-bold uppercase tracking-wider text-white">
          AI-Accelerated Delivery
        </span>
        <h2 class="mt-4 text-2xl font-bold sm:text-3xl">
          Faster Prototyping & Clean Code With ChatGPT, Gemini, Claude & DeepSeek
        </h2>
        <p class="mt-3 max-w-3xl text-sm leading-relaxed text-blue-100 sm:text-base">
          I combine strong web development fundamentals with modern AI tools to speed up prototyping, refine UI structure, debug issues efficiently, and ship reliable web applications on schedule.
        </p>
      </div>
    </div>
  </section>

  <!-- Contact / CTA Footer -->
  <footer id="contact" class="border-t border-slate-200 bg-white py-12">
    <div class="mx-auto flex max-w-6xl flex-col items-start justify-between gap-6 px-4 sm:flex-row sm:items-center sm:px-6">
      <div>
        <h2 class="text-xl font-bold text-slate-950">
          Have a web development project in mind?
        </h2>
        <p class="mt-1 text-sm text-slate-600">
          Saha Corporation — Custom Web Applications, APIs, Databases & Cloud Deployment.
        </p>
      </div>
      <a
        href="mailto:Shawongaming306@gmail.com"
        class="rounded-lg bg-red-600 px-6 py-3 text-sm font-semibold text-white shadow-sm transition hover:bg-red-700"
      >
        Get In Touch
      </a>
    </div>
  </footer>

</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Updated index.html with Shawongaming306@gmail.com successfully.")