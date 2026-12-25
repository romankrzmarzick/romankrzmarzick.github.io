/* =========================================================================
   CONTENT — this is the only file you need to edit for normal updates.
   Everything below feeds the pages automatically. Add, remove, or reorder
   items freely; the site re-renders around whatever is here.

   Everything in here is real. If you add something, keep it that way — this
   file is what strangers read about you.
   ========================================================================= */

const SITE = {
  /* ---------- Identity ---------- */
  name: "Roman Krzmarzick",
  initials: "RK",
  role: "Mechanical Engineering Major",
  tagline: "Mechanical engineering major at St. Ambrose University.",
  location: "Bettendorf, Iowa",
  email: "romankrzmarzick@gmail.com",
  // Used for SEO tags + sitemap. Change if you add a custom domain.
  url: "https://romankrzmarzick.github.io",

  // Short blurb for search results / link previews (keep near 155 characters).
  metaDescription:
    "Roman Krzmarzick, mechanical engineering major at St. Ambrose University, from Bettendorf, Iowa. Seeking a summer 2027 internship. Python projects, soccer, and a year lived abroad.",

  availability: "Open to summer 2027 internships",

  /* ---------- Social links ----------
     Delete any line you do not want shown. `icon` must match an icon name
     defined in site.js (handshake, github, mail, linkedin, instagram, x).    */
  socials: [
    { label: "LinkedIn", href: "https://www.linkedin.com/in/roman-krzmarzick-969500424", icon: "linkedin" },
    { label: "Handshake", href: "https://sau.joinhandshake.com/profiles/8kvv73", icon: "handshake" },
    { label: "GitHub", href: "https://github.com/romankrzmarzick", icon: "github" },
    { label: "Email", href: "mailto:romankrzmarzick@gmail.com", icon: "mail" },
  ],

  /* ---------- Home page ---------- */
  home: {
    // These three drive the homepage hero. Use **double asterisks** for bold.
    headlineTop: "Roman Krzmarzick",
    headlineBottom: "",
    // Empty = no paragraph under the headline. Add a sentence here to bring it back.
    intro: "",
    // Small facts under the hero.
    quickFacts: [
      { label: "School", value: "St. Ambrose University" },
      { label: "Major", value: "Mechanical Engineering" },
      { label: "Class of", value: "2030" },
      { label: "Home", value: "Bettendorf, Iowa" },
    ],
  },

  /* ---------- Skills ----------
     Used on the Resume page. Groups render in order.
     Only list things you'd be comfortable being asked about in an interview.  */
  skills: [
    { group: "CAD", items: ["SolidWorks"] },
    { group: "Programming", items: ["Python", "MATLAB"] },
    { group: "Data", items: ["Excel"] },
  ],

  /* ---------- Projects ----------
     `tags` power the filter chips and the search box.
     `image` is optional — leave it out and a gradient card is generated.
     `video` adds a play button that opens the clip in a lightbox.
     `gallery` (a list of { src, caption }) adds a button that opens the images
     in the same lightbox with prev/next. Use one or the other per card.
     Any link you omit simply doesn't render.                                 */
  projects: [
    {
      title: "Coffee Sales Dashboard",
      year: "2026",
      status: "Complete",
      blurb:
        "An Excel dashboard built from 1,000 rows of raw coffee shop orders. Filter by date, roast, bag size, or loyalty card and every chart updates.",
      tags: ["Data", "Excel"],
      tech: ["Excel", "Pivot tables", "XLOOKUP"],
      featured: true,
      image: "assets/media/coffee-dashboard.png",
      links: {
        repo: "https://github.com/romankrzmarzick/Coffee-Shop-Analysis",
      },
    },
    {
      title: "Engine",
      year: "2026",
      status: "Complete",
      blurb:
        "An animation of an engine.",
      tags: ["CAD", "Animation"],
      tech: ["SolidWorks"],
      featured: true,
      image: "assets/media/EngineExploSS.png",
      video: "assets/media/EngineVideo.mp4",
    },
    {
      title: "2D Platformer Game",
      year: "2026",
      status: "Complete",
      blurb:
        "A 2D platformer I built in Python to teach myself the language. The player can run, jump, dash, and climb walls.",
      tags: ["Game Dev", "Python"],
      tech: ["Python", "pygame"],
      featured: true,
      image: "assets/media/celeste-clone.png",
      video: "assets/media/celeste-clone.mp4",
      links: {
        repo: "https://github.com/romankrzmarzick/CelesteClone",
      },
    },
  ],

  /* ---------- Experience ----------
     Feeds the printable resume on resume.html. The PDF is generated
     separately by tools/make_resume.py, so update both.                     */
  experience: [
    {
      date: "2023 - 2025, 2026 - Present",
      title: "Soccer Referee",
      org: "US Soccer (USSF) · Quad Cities, IA",
      current: true,
      bullets: [
        "Officiate youth matches as part of a referee crew. I read the game, make calls in real time, and stay level with coaches and parents when calls get contested.",
        "Paused during my year in the Czech Republic and picked it back up when I came home.",
      ],
    },
    {
      date: "Fall 2026 - Present",
      title: "Men's Soccer",
      org: "St. Ambrose University",
      current: true,
      bullets: [
        "Play for the St. Ambrose men's soccer team while carrying a full engineering course load.",
      ],
    },
  ],

  /* ---------- Resume ---------- */
  resume: {
    // Drop a PDF at this path and the page embeds it automatically.
    // Until then the page shows a formatted HTML resume you can print to PDF.
    pdf: "assets/Roman-Krzmarzick-Resume.pdf?v=f919010b",
    updated: "December 2026",
    education: [
      {
        school: "St. Ambrose University",
        degree: "B.S. Mechanical Engineering",
        where: "Davenport, Iowa",
        date: "2026 - 2030 (expected)",
        bullets: [
          // Add GPA, scholarships, or honors once you have them.
          "Freshman, Fall 2026 - present.",
        ],
      },
      {
        school: "Pleasant Valley High School",
        degree: "High School Diploma",
        where: "",
        date: "Graduated 2025",
        bullets: ["3.6 GPA."],
      },
    ],
  },
};

// Make available to the page scripts.
window.SITE = SITE;
