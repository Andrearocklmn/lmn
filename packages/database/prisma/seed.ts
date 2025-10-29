import {
  PrismaClient,
  Prisma,
  TitleType,
  AssetStatus,
  ProfileType,
  RatingValue,
  JobStatus,
  UserRole,
} from '@prisma/client';
import bcrypt from 'bcrypt';

const prisma = new PrismaClient();

const ASSET_BASE_URL = 'https://cdn.example.com';
const DEMO_ACCOUNT_PASSWORD = 'DemoPass123!';

const genreNames = [
  'Action',
  'Adventure',
  'Drama',
  'Comedy',
  'Sci-Fi',
  'Fantasy',
  'Thriller',
  'Mystery',
  'Documentary',
  'Family',
  'Romance',
  'Crime',
  'History',
];

const peopleSeeds = [
  {
    fullName: 'Avery Johnson',
    biography: 'Award-winning director known for grounded science fiction epics.',
  },
  {
    fullName: 'Morgan Lee',
    biography: 'Critically acclaimed performer with a background in stage and screen.',
  },
  {
    fullName: 'Jordan Kim',
    biography: 'Composer crafting atmospheric soundscapes for genre-bending stories.',
  },
  {
    fullName: 'Taylor Smith',
    biography: 'Producer focused on elevated thrillers and ensemble dramas.',
  },
  {
    fullName: 'Riley Patel',
    biography: 'Screenwriter celebrated for heartfelt family adventures.',
  },
  {
    fullName: 'Samira Chen',
    biography: 'Versatile actor bringing nuanced performances to fantastical worlds.',
  },
];

const movieSeeds = [
  {
    name: 'Starlight Odyssey',
    description: 'A deep-space crew uncovers a mysterious signal that challenges everything they know about humanity\'s origins.',
    genres: ['Sci-Fi', 'Adventure'],
    releaseYear: 2021,
    runtime: 124,
    rating: 'PG-13',
  },
  {
    name: 'Echoes of Tomorrow',
    description: 'When time fractures in a small town, a professor must decide which timeline is worth saving.',
    genres: ['Drama', 'Sci-Fi'],
    releaseYear: 2022,
    runtime: 118,
    rating: 'PG-13',
  },
  {
    name: 'Crimson Meridian',
    description: 'An elite rescue pilot races against the clock to stop a rogue AI before it launches a global strike.',
    genres: ['Action', 'Thriller'],
    releaseYear: 2019,
    runtime: 132,
    rating: 'PG-13',
  },
  {
    name: 'Whispering Pines',
    description: 'A grieving son returns home to a mountain town where the forest holds clues to his family history.',
    genres: ['Drama', 'Mystery'],
    releaseYear: 2020,
    runtime: 105,
    rating: 'PG',
  },
  {
    name: 'Neon Skyline',
    description: 'A street racer-turned-detective hunts for a syndicate smuggling experimental tech through the city.',
    genres: ['Action', 'Sci-Fi'],
    releaseYear: 2018,
    runtime: 110,
    rating: 'PG-13',
  },
  {
    name: 'Aurora\'s Promise',
    description: 'A healer from a remote village must master ancient magic to stop a consuming darkness.',
    genres: ['Fantasy', 'Drama'],
    releaseYear: 2023,
    runtime: 126,
    rating: 'PG-13',
  },
  {
    name: 'Harbor Lights',
    description: 'Two strangers bond over restoring a historic lighthouse while confronting their past.',
    genres: ['Romance', 'Drama'],
    releaseYear: 2017,
    runtime: 98,
    rating: 'PG',
  },
  {
    name: 'Ironbound',
    description: 'A disgraced agent assembles a team to protect a whistleblower from an unstoppable cartel.',
    genres: ['Action', 'Thriller'],
    releaseYear: 2021,
    runtime: 140,
    rating: 'R',
  },
  {
    name: 'Paper Planets',
    description: 'A brother and sister launch a DIY space program to keep their family together.',
    genres: ['Comedy', 'Family'],
    releaseYear: 2016,
    runtime: 95,
    rating: 'PG',
  },
  {
    name: 'Last Broadcast',
    description: 'Documentarians uncover a conspiracy while filming the final transmission of a pirate radio station.',
    genres: ['Thriller', 'Documentary'],
    releaseYear: 2024,
    runtime: 101,
    rating: 'PG-13',
  },
];

const seriesSeeds = [
  {
    name: 'Midnight Harbor',
    description: 'A coastal detective solves paranormal cases that surface with the changing tides.',
    genres: ['Drama', 'Mystery'],
    releaseYear: 2020,
    rating: 'TV-14',
    episodeRuntime: 48,
    episodes: [
      { name: 'Low Tide', synopsis: 'Detective Vega tracks a series of disappearances linked to a submerged ruin.' },
      { name: 'Storm Warning', synopsis: 'An approaching storm awakens a restless spirit guarding buried secrets.' },
    ],
  },
  {
    name: 'Quantum Divide',
    description: 'Scientists experiment with teleportation and fracture reality in the process.',
    genres: ['Sci-Fi', 'Thriller'],
    releaseYear: 2023,
    rating: 'TV-MA',
    episodeRuntime: 52,
    episodes: [
      { name: 'First Jump', synopsis: 'A lab breakthrough invites corporate espionage and unintended consequences.' },
      { name: 'Entanglement', synopsis: 'Parallel versions of the team collide as timelines twist together.' },
    ],
  },
  {
    name: 'Summit Base',
    description: 'An alpine search-and-rescue team faces extreme missions and personal rivalries.',
    genres: ['Action', 'Adventure'],
    releaseYear: 2019,
    rating: 'TV-14',
    episodeRuntime: 46,
    episodes: [
      { name: 'Altitude', synopsis: 'A daring helicopter rescue reveals a hidden military operation.' },
      { name: 'Whiteout', synopsis: 'A sudden blizzard traps the team with a dangerous prisoner.' },
    ],
  },
  {
    name: 'Fractured Realm',
    description: 'Royal siblings navigate shifting alliances in a land splintered by magic.',
    genres: ['Fantasy', 'Drama'],
    releaseYear: 2021,
    rating: 'TV-14',
    episodeRuntime: 55,
    episodes: [
      { name: 'Shattered Crown', synopsis: 'The heir discovers a forbidden alliance that could break tradition.' },
      { name: 'Veil of Ash', synopsis: 'A forgotten prophecy reveals the cost of restoring balance.' },
    ],
  },
  {
    name: 'Signal Lost',
    description: 'A journalist uncovers a rogue satellite network broadcasting messages from the future.',
    genres: ['Sci-Fi', 'Thriller'],
    releaseYear: 2022,
    rating: 'TV-14',
    episodeRuntime: 50,
    episodes: [
      { name: 'Distortion', synopsis: 'A pirate transmission hints at a disaster that must be prevented.' },
      { name: 'Feedback Loop', synopsis: 'Facing public skepticism, the team deciphers a cryptic warning.' },
    ],
  },
  {
    name: 'Cedar Falls',
    description: 'A psychologist returns to her hometown to uncover why residents share the same dream.',
    genres: ['Drama', 'Mystery'],
    releaseYear: 2018,
    rating: 'TV-PG',
    episodeRuntime: 44,
    episodes: [
      { name: 'Awakening', synopsis: 'A patient describes a shared memory that predates the town itself.' },
      { name: 'The River Below', synopsis: 'Hidden tunnels under Cedar Falls point to a forgotten tragedy.' },
    ],
  },
  {
    name: 'Sky Patrol',
    description: 'Teens at an elite flight academy tackle aerial challenges and secret missions.',
    genres: ['Family', 'Adventure'],
    releaseYear: 2017,
    rating: 'TV-PG',
    episodeRuntime: 42,
    episodes: [
      { name: 'Lift Off', synopsis: 'Cadets race to restore an aging aircraft before inspection.' },
      { name: 'Thermal Draft', synopsis: 'A training exercise turns into a real rescue operation.' },
    ],
  },
  {
    name: 'Silver District',
    description: 'An investigative team maps crime syndicates operating out of a futuristic mega-city.',
    genres: ['Crime', 'Thriller'],
    releaseYear: 2020,
    rating: 'TV-MA',
    episodeRuntime: 50,
    episodes: [
      { name: 'Neon Shadows', synopsis: 'A hacker leads the team to a smuggling ring beneath the city.' },
      { name: 'Broken Lines', synopsis: 'Evidence of corruption reaches the highest levels of power.' },
    ],
  },
  {
    name: 'Dreamweavers',
    description: 'An artist collective discovers they can bring ideas to life through shared lucid dreams.',
    genres: ['Fantasy', 'Family'],
    releaseYear: 2021,
    rating: 'TV-PG',
    episodeRuntime: 45,
    episodes: [
      { name: 'Canvas', synopsis: 'The group pulls a friend out of a nightmare that refuses to end.' },
      { name: 'Palette', synopsis: 'Competing visions threaten to unravel the dream world.' },
    ],
  },
  {
    name: 'Atlas Rising',
    description: 'Each episode chronicles an expedition uncovering lost civilizations and their technology.',
    genres: ['Documentary', 'History'],
    releaseYear: 2024,
    rating: 'TV-PG',
    episodeRuntime: 49,
    episodes: [
      { name: 'Sunken Empires', synopsis: 'Divers reveal an underwater city with advanced engineering.' },
      { name: 'Sky Temples', synopsis: 'A mountaintop dig uncovers evidence of zero-emission flight.' },
    ],
  },
];

const slugify = (value: string) =>
  value
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/(^-|-$)+/g, '');

const addDays = (date: Date, days: number) => new Date(date.getTime() + days * 24 * 60 * 60 * 1000);

async function resetDatabase() {
  await prisma.playbackEvent.deleteMany();
  await prisma.recommendationSeed.deleteMany();
  await prisma.rating.deleteMany();
  await prisma.playbackProgress.deleteMany();
  await prisma.watchlistItem.deleteMany();
  await prisma.billingEvent.deleteMany();
  await prisma.subscription.deleteMany();
  await prisma.session.deleteMany();
  await prisma.account.deleteMany();
  await prisma.verificationToken.deleteMany();
  await prisma.profile.deleteMany();
  await prisma.audioTrack.deleteMany();
  await prisma.subtitleTrack.deleteMany();
  await prisma.asset.deleteMany();
  await prisma.imageAsset.deleteMany();
  await prisma.ingestionJob.deleteMany();
  await prisma.episode.deleteMany();
  await prisma.season.deleteMany();
  await prisma.credit.deleteMany();
  await prisma.person.deleteMany();
  await prisma.titleGenre.deleteMany();
  await prisma.genre.deleteMany();
  await prisma.title.deleteMany();
  await prisma.user.deleteMany();
}

async function seedGenres() {
  await prisma.genre.createMany({
    data: genreNames.map((name) => ({ name })),
    skipDuplicates: true,
  });
  const genres = await prisma.genre.findMany();
  return new Map(genres.map((genre) => [genre.name, genre]));
}

async function seedPeople() {
  const people = [];
  for (const person of peopleSeeds) {
    const record = await prisma.person.create({ data: person });
    people.push(record);
  }
  return people;
}

async function main() {
  await resetDatabase();

  const genreMap = await seedGenres();
  const people = await seedPeople();
  const passwordHash = await bcrypt.hash(DEMO_ACCOUNT_PASSWORD, 10);

  const requireGenreId = (name: string) => {
    const genre = genreMap.get(name);
    if (!genre) {
      throw new Error(`Unknown genre: ${name}`);
    }
    return genre.id;
  };

  const user = await prisma.user.create({
    data: {
      name: 'Demo Account',
      email: 'demo@example.com',
      emailVerified: new Date(),
      passwordHash,
      role: UserRole.ADMIN,
      profiles: {
        create: [
          {
            name: 'Alice',
            type: ProfileType.ADULT,
            avatarUrl: `${ASSET_BASE_URL}/avatars/alice.png`,
            isDefault: true,
          },
          {
            name: 'Max',
            type: ProfileType.KID,
            avatarUrl: `${ASSET_BASE_URL}/avatars/max.png`,
          },
        ],
      },
    },
    include: {
      profiles: true,
    },
  });

  const primaryProfile =
    user.profiles.find((profile) => profile.isDefault) ??
    user.profiles.find((profile) => profile.type === ProfileType.ADULT) ??
    user.profiles[0];
  const kidsProfile =
    user.profiles.find((profile) => profile.type === ProfileType.KID) ?? user.profiles[0];

  if (primaryProfile) {
    await prisma.user.update({
      where: { id: user.id },
      data: { activeProfileId: primaryProfile.id },
    });
  }

  const subscription = await prisma.subscription.create({
    data: {
      userId: user.id,
      plan: 'premium',
      status: 'active',
      startDate: new Date(),
      renewsAt: addDays(new Date(), 30),
      metadata: {
        provider: 'stripe',
        planTier: '4k',
      },
    },
  });

  await prisma.billingEvent.create({
    data: {
      subscriptionId: subscription.id,
      eventType: 'payment',
      amount: new Prisma.Decimal('14.99'),
      currency: 'USD',
      occurredAt: new Date(),
      externalId: 'ch_demo_001',
      metadata: {
        receiptEmail: user.email,
      },
    },
  });

  const createdTitles: { id: string; slug: string; type: TitleType }[] = [];
  const allEpisodes: { id: string; titleId: string; name: string; slug: string; episodeNumber: number }[] = [];
  let creditPointer = 0;

  for (const movie of movieSeeds) {
    const slug = slugify(movie.name);
    const creditSet = [
      {
        role: 'Director',
        order: 0,
        person: { connect: { id: people[creditPointer % people.length].id } },
      },
      {
        role: 'Cast',
        character: 'Lead',
        order: 1,
        person: { connect: { id: people[(creditPointer + 1) % people.length].id } },
      },
    ];
    creditPointer += 2;

    const title = await prisma.title.create({
      data: {
        name: movie.name,
        slug,
        description: movie.description,
        type: TitleType.MOVIE,
        releaseDate: new Date(`${movie.releaseYear}-01-01T00:00:00.000Z`),
        runtime: movie.runtime,
        rating: movie.rating,
        originalLanguage: 'en',
        genres: {
          create: movie.genres.map((genreName) => ({
            genre: {
              connect: {
                id: requireGenreId(genreName),
              },
            },
          })),
        },
        images: {
          create: [
            {
              type: 'POSTER',
              url: `${ASSET_BASE_URL}/images/${slug}-poster.jpg`,
              width: 1000,
              height: 1500,
            },
            {
              type: 'BACKGROUND',
              url: `${ASSET_BASE_URL}/images/${slug}-background.jpg`,
              width: 1920,
              height: 1080,
            },
          ],
        },
        credits: {
          create: creditSet,
        },
      },
    });

    createdTitles.push({ id: title.id, slug, type: TitleType.MOVIE });

    const episode = await prisma.episode.create({
      data: {
        titleId: title.id,
        episodeNumber: 1,
        name: movie.name,
        synopsis: movie.description,
        runtime: movie.runtime,
        releaseDate: new Date(`${movie.releaseYear}-01-01T00:00:00.000Z`),
      },
    });

    allEpisodes.push({
      id: episode.id,
      titleId: title.id,
      name: episode.name,
      slug,
      episodeNumber: episode.episodeNumber,
    });

    await prisma.asset.create({
      data: {
        titleId: title.id,
        episodeId: episode.id,
        type: 'PRIMARY',
        status: AssetStatus.READY,
        sourceUrl: `${ASSET_BASE_URL}/video/${slug}.mp4`,
        playbackUrl: `${ASSET_BASE_URL}/video/${slug}.m3u8`,
        duration: movie.runtime ? movie.runtime * 60 : null,
        bitrate: 5000000,
        codec: 'h264',
        container: 'mp4',
        audioTracks: {
          create: [
            {
              language: 'en',
              channels: '5.1',
              codec: 'aac',
              bitrate: 192000,
              url: `${ASSET_BASE_URL}/audio/${slug}-en.m4a`,
            },
          ],
        },
        subtitleTracks: {
          create: [
            {
              language: 'en',
              closedCaption: true,
              url: `${ASSET_BASE_URL}/subtitles/${slug}-en.vtt`,
            },
            {
              language: 'es',
              closedCaption: false,
              url: `${ASSET_BASE_URL}/subtitles/${slug}-es.vtt`,
            },
          ],
        },
      },
    });
  }

  for (const series of seriesSeeds) {
    const slug = slugify(series.name);
    const creditSet = [
      {
        role: 'Showrunner',
        order: 0,
        person: { connect: { id: people[creditPointer % people.length].id } },
      },
      {
        role: 'Cast',
        character: 'Lead',
        order: 1,
        person: { connect: { id: people[(creditPointer + 1) % people.length].id } },
      },
    ];
    creditPointer += 2;

    const title = await prisma.title.create({
      data: {
        name: series.name,
        slug,
        description: series.description,
        type: TitleType.SERIES,
        releaseDate: new Date(`${series.releaseYear}-01-01T00:00:00.000Z`),
        rating: series.rating,
        originalLanguage: 'en',
        genres: {
          create: series.genres.map((genreName) => ({
            genre: {
              connect: {
                id: requireGenreId(genreName),
              },
            },
          })),
        },
        images: {
          create: [
            {
              type: 'POSTER',
              url: `${ASSET_BASE_URL}/images/${slug}-poster.jpg`,
              width: 1000,
              height: 1500,
            },
            {
              type: 'BACKGROUND',
              url: `${ASSET_BASE_URL}/images/${slug}-background.jpg`,
              width: 1920,
              height: 1080,
            },
          ],
        },
        credits: {
          create: creditSet,
        },
      },
    });

    createdTitles.push({ id: title.id, slug, type: TitleType.SERIES });

    const season = await prisma.season.create({
      data: {
        titleId: title.id,
        seasonNumber: 1,
        name: `${series.name} Season 1`,
        description: `Season one of ${series.name}.`,
        releaseDate: new Date(`${series.releaseYear}-01-01T00:00:00.000Z`),
        episodes: {
          create: series.episodes.map((episode, index) => ({
            title: { connect: { id: title.id } },
            episodeNumber: index + 1,
            name: episode.name,
            synopsis: episode.synopsis,
            runtime: series.episodeRuntime,
            releaseDate: new Date(`${series.releaseYear}-0${index + 1}-01T00:00:00.000Z`),
          })),
        },
      },
      include: {
        episodes: true,
      },
    });

    for (const episode of season.episodes) {
      allEpisodes.push({
        id: episode.id,
        titleId: title.id,
        name: episode.name,
        slug,
        episodeNumber: episode.episodeNumber,
      });

      await prisma.asset.create({
        data: {
          titleId: title.id,
          episodeId: episode.id,
          type: 'PRIMARY',
          status: AssetStatus.READY,
          sourceUrl: `${ASSET_BASE_URL}/video/${slug}-s${season.seasonNumber}e${episode.episodeNumber}.mp4`,
          playbackUrl: `${ASSET_BASE_URL}/video/${slug}-s${season.seasonNumber}e${episode.episodeNumber}.m3u8`,
          duration: series.episodeRuntime * 60,
          bitrate: 4800000,
          codec: 'h265',
          container: 'mp4',
          audioTracks: {
            create: [
              {
                language: 'en',
                channels: '5.1',
                codec: 'aac',
                bitrate: 192000,
                url: `${ASSET_BASE_URL}/audio/${slug}-s${season.seasonNumber}e${episode.episodeNumber}-en.m4a`,
              },
            ],
          },
          subtitleTracks: {
            create: [
              {
                language: 'en',
                closedCaption: true,
                url: `${ASSET_BASE_URL}/subtitles/${slug}-s${season.seasonNumber}e${episode.episodeNumber}-en.vtt`,
              },
            ],
          },
        },
      });
    }
  }

  const titleLookup = new Map(createdTitles.map((entry) => [entry.id, entry]));

  const watchlistSelections = createdTitles.slice(0, 5);
  for (const item of watchlistSelections) {
    await prisma.watchlistItem.create({
      data: {
        userId: user.id,
        profileId: primaryProfile.id,
        titleId: item.id,
      },
    });
  }

  const firstMovieEpisode = allEpisodes.find((episode) => titleLookup.get(episode.titleId)?.type === TitleType.MOVIE);
  const firstSeriesEpisode = allEpisodes.find((episode) => titleLookup.get(episode.titleId)?.type === TitleType.SERIES);

  if (firstMovieEpisode) {
    await prisma.playbackProgress.create({
      data: {
        userId: user.id,
        profileId: primaryProfile.id,
        titleId: firstMovieEpisode.titleId,
        episodeId: firstMovieEpisode.id,
        positionSeconds: 1_800,
        durationSeconds: 7_440,
        completed: false,
      },
    });
  }

  if (firstSeriesEpisode) {
    await prisma.playbackProgress.create({
      data: {
        userId: user.id,
        profileId: kidsProfile.id,
        titleId: firstSeriesEpisode.titleId,
        episodeId: firstSeriesEpisode.id,
        positionSeconds: 900,
        durationSeconds: 2_880,
        completed: false,
      },
    });
  }

  if (firstMovieEpisode) {
    await prisma.rating.create({
      data: {
        userId: user.id,
        profileId: primaryProfile.id,
        titleId: firstMovieEpisode.titleId,
        episodeId: firstMovieEpisode.id,
        rating: RatingValue.FIVE,
        review: 'An inspiring mix of science fiction and character drama.',
      },
    });
  }

  if (firstSeriesEpisode) {
    await prisma.rating.create({
      data: {
        userId: user.id,
        profileId: kidsProfile.id,
        titleId: firstSeriesEpisode.titleId,
        episodeId: firstSeriesEpisode.id,
        rating: RatingValue.FOUR,
        review: 'Great world-building and a cliffhanger ending!',
      },
    });
  }

  for (const title of createdTitles.slice(0, 3)) {
    await prisma.recommendationSeed.create({
      data: {
        userId: user.id,
        profileId: primaryProfile.id,
        titleId: title.id,
        source: 'seeded-curation',
        weight: 1.0,
      },
    });
  }

  if (firstMovieEpisode) {
    await prisma.playbackEvent.createMany({
      data: [
        {
          userId: user.id,
          profileId: primaryProfile.id,
          titleId: firstMovieEpisode.titleId,
          episodeId: firstMovieEpisode.id,
          eventType: 'START',
          playbackPosition: 0,
          device: {
            platform: 'web',
            os: 'macOS',
          },
          context: {
            quality: '1080p',
          },
        },
        {
          userId: user.id,
          profileId: primaryProfile.id,
          titleId: firstMovieEpisode.titleId,
          episodeId: firstMovieEpisode.id,
          eventType: 'PAUSE',
          playbackPosition: 1_200,
          device: {
            platform: 'web',
            os: 'macOS',
          },
          context: {
            reason: 'user_initiated',
          },
        },
      ],
    });
  }

  if (createdTitles.length > 0) {
    await prisma.ingestionJob.create({
      data: {
        titleId: createdTitles[0].id,
        jobType: 'metadata-import',
        status: JobStatus.COMPLETED,
        payload: {
          source: 'seed-script',
        },
        result: {
          recordsProcessed: 1,
        },
        startedAt: new Date(),
        completedAt: new Date(),
      },
    });
  }

  console.log('Database seeded with demo content.');
}

main()
  .catch((error) => {
    console.error('Failed to seed database:', error);
    process.exit(1);
  })
  .finally(async () => {
    await prisma.$disconnect();
  });
