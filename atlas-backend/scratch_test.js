import { PrismaClient } from '@prisma/client';
import { config } from 'dotenv';
config({ path: '.dev.vars' });

async function main() {
  const urls = [
    'postgresql://postgres@localhost:5432/postgres',
    'postgresql://postgres:postgres@localhost:5432/postgres',
    'postgresql://postgres:admin@localhost:5432/postgres',
    'postgresql://postgres:admin123@localhost:5432/postgres',
    'postgresql://postgres:postgres123@localhost:5432/postgres',
    'postgresql://postgres:1234@localhost:5432/postgres',
    'postgresql://postgres:12345@localhost:5432/postgres',
    'postgresql://rithe@localhost:5432/postgres',
    'postgresql://rithe:postgres@localhost:5432/postgres',
  ];
  for (const url of urls) {
    console.log(`Trying URL: ${url.replace(/:[^@/]+@/, ':***@')}`);
    const prisma = new PrismaClient({
      datasources: {
        db: { url }
      }
    });

    try {
      const res = await prisma.$queryRaw`SELECT 1 as num`;
      console.log(`=> SUCCESS with URL: ${url}`);
      await prisma.$disconnect();
      break;
    } catch (err) {
      console.log(`=> FAILED:`, err.message ? err.message.substring(0, 150) : err);
      await prisma.$disconnect();
    }
  }
}

main();

