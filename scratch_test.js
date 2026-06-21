import { PrismaClient } from '@prisma/client';
import { config } from 'dotenv';
config({ path: 'atlas-backend/.dev.vars' });

async function main() {
  console.log("DATABASE_URL:", process.env.DATABASE_URL);
  const prisma = new PrismaClient({
    datasources: {
      db: { url: process.env.DATABASE_URL }
    }
  });

  try {
    const res = await prisma.$queryRaw`SELECT 1 as num`;
    console.log("Success:", res);
  } catch (err) {
    console.error("Error:", err);
  } finally {
    await prisma.$disconnect();
  }
}

main();
