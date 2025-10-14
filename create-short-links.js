#!/usr/bin/env node

/**
 * Create short links for Beyond the Swamp audio files using Short.io API
 */

const axios = require('axios');
const fs = require('fs');
const path = require('path');
require('dotenv').config({ path: '/Users/paulmarshall/Documents/GitHub/SkylerThomas/.env' });

const API_KEY = process.env.SHORT_IO_API_KEY;
const SHORT_IO_API = 'https://api.short.io/links';

if (!API_KEY) {
  console.error('ERROR: SHORT_IO_API_KEY not found in .env file');
  console.error('Please add: SHORT_IO_API_KEY=your_api_key_here to your .env file');
  process.exit(1);
}

// Audio URLs for Beyond the Swamp (Book 2)
// Note: Some songs still need URLs - marked as null
const audioUrls = [
  // MOVEMENT 1: Identity
  { chapter: 1, name: 'Named By God', url: null }, // URL needed
  { chapter: 2, name: 'In His Image', url: 'https://www.skylerthomas.com/wp-content/uploads/2025/01/In-His-Image-Duet-Vocal.mp3' },
  { chapter: 3, name: 'You Still Know My Name', url: 'https://www.skylerthomas.com/wp-content/uploads/2025/07/You-Still-Know-My-Name-Remastered.mp3' },
  { chapter: 4, name: 'Why Didn\'t You Tell Me About Jesus', url: 'https://www.skylerthomas.com/wp-content/uploads/2025/06/Why-Didnt-You-Tell-Me-Remastered.mp3' },

  // MOVEMENT 2: Maturity
  { chapter: 5, name: 'The Fruit of His Spirit', url: 'https://www.skylerthomas.com/wp-content/uploads/2025/01/Fruit-of-the-Spirit-Female-1.mp3' },
  { chapter: 6, name: 'The Rhythm of Life', url: null }, // URL needed
  { chapter: 7, name: 'I Will Serve', url: null }, // Need mp3 (only video found)
  { chapter: 8, name: 'No Good Deed', url: null }, // URL needed

  // MOVEMENT 3: Intimacy
  { chapter: 9, name: 'What is Prayer?', url: 'https://www.skylerthomas.com/wp-content/uploads/2025/01/What-is-Prayer-Male-Vocal.mp3' },
  { chapter: 10, name: 'One Note', url: null }, // URL needed
  { chapter: 11, name: 'Holy Communion', url: 'https://www.skylerthomas.com/wp-content/uploads/2025/07/Holy-Communion-Remastered.mp3' },
  { chapter: 12, name: 'Lord We Lift Our Hearts', url: 'https://www.skylerthomas.com/wp-content/uploads/2025/01/Lord-We-Life-Our-Hearts-Acappella-Choir.mp3' },

  // MOVEMENT 4: Perseverance
  { chapter: 13, name: 'When the Promise Hurts', url: 'https://www.skylerthomas.com/wp-content/uploads/2025/07/When-the-Promise-Hurts-Edit-Remastered-x2-Edit-Edit.mp3' },
  { chapter: 14, name: 'The Heart of Glass', url: null }, // URL needed
  { chapter: 15, name: 'Forgiveness Requires Remembrance', url: 'https://www.skylerthomas.com/wp-content/uploads/2025/02/Forgiveness-Duet.mp3' },

  // MOVEMENT 5: Victory
  { chapter: 16, name: 'The Battle Is Won', url: null }, // URL needed
  { chapter: 17, name: 'What\'s Heaven Like?', url: null }, // URL needed
  { chapter: 18, name: 'The Rose', url: 'http://www.skylerthomas.com/wp-content/uploads/2015/01/The-Rose-Studio-Version.mp3' },
];

async function getDomains() {
  try {
    const response = await axios.get('https://api.short.io/api/domains', {
      headers: {
        'Authorization': API_KEY
      }
    });
    return response.data;
  } catch (error) {
    console.error('Error fetching domains:', error.response?.data || error.message);
    throw error;
  }
}

async function createShortLink(domain, originalUrl, title) {
  try {
    const response = await axios.post(SHORT_IO_API, {
      domain: domain,
      originalURL: originalUrl,
      title: title
    }, {
      headers: {
        'Authorization': API_KEY,
        'Content-Type': 'application/json'
      }
    });
    return response.data;
  } catch (error) {
    if (error.response?.status === 409) {
      // Link already exists
      return { error: 'Link already exists', shortURL: null };
    }
    console.error(`Error creating short link for ${title}:`, error.response?.data || error.message);
    return null;
  }
}

async function main() {
  console.log('========================================');
  console.log('Beyond the Swamp - Creating Short Links');
  console.log('========================================\n');

  // Get available domains
  console.log('Fetching available domains...');
  const domains = await getDomains();

  if (!domains || domains.length === 0) {
    console.error('No domains found in your Short.io account');
    return;
  }

  console.log(`Found ${domains.length} domain(s):`);
  domains.forEach((d, i) => console.log(`  ${i + 1}. ${d.hostname}`));

  // Use go.skylerthomas.com if available, otherwise first domain
  let domain = domains.find(d => d.hostname === 'go.skylerthomas.com');
  if (!domain) {
    domain = domains[0];
  }

  console.log(`\nUsing domain: ${domain.hostname}\n`);

  const results = [];
  const skipped = [];
  const errors = [];

  // Create short links for each audio file
  for (const audio of audioUrls) {
    if (!audio.url) {
      console.log(`Chapter ${audio.chapter}: ${audio.name}`);
      console.log(`  ⚠️  SKIPPED - No URL provided`);
      skipped.push(audio);
      continue;
    }

    console.log(`Chapter ${audio.chapter}: ${audio.name}`);
    const result = await createShortLink(domain.hostname, audio.url, `Beyond the Swamp Ch${audio.chapter} - ${audio.name}`);

    if (result && result.error) {
      console.log(`  ℹ️  Link already exists`);
      skipped.push({
        ...audio,
        reason: 'Already exists'
      });
    } else if (result) {
      console.log(`  ✓ Created: ${result.shortURL}`);
      results.push({
        chapter: audio.chapter,
        name: audio.name,
        originalUrl: audio.url,
        shortUrl: result.shortURL
      });
    } else {
      console.log(`  ✗ Failed to create short link`);
      errors.push(audio);
    }

    // Small delay to avoid rate limiting
    await new Promise(resolve => setTimeout(resolve, 500));
  }

  // Save results to JSON file
  const outputFile = 'beyond-the-swamp-short-links.json';
  const outputData = {
    created: results,
    skipped: skipped,
    errors: errors,
    summary: {
      total: audioUrls.length,
      created: results.length,
      skipped: skipped.length,
      errors: errors.length,
      missingUrls: skipped.filter(s => !s.url).length
    }
  };

  fs.writeFileSync(outputFile, JSON.stringify(outputData, null, 2));

  // Also save a simple text mapping
  const mappingFile = 'beyond-the-swamp-url-mapping.txt';
  let mappingText = 'Beyond the Swamp - URL Mapping\n';
  mappingText += '='.repeat(60) + '\n\n';

  results.forEach(r => {
    mappingText += `Chapter ${r.chapter}: ${r.name}\n`;
    mappingText += `Short URL: ${r.shortUrl}\n`;
    mappingText += `Full URL:  ${r.originalUrl}\n\n`;
  });

  if (skipped.length > 0) {
    mappingText += '\n' + '-'.repeat(60) + '\n';
    mappingText += 'SKIPPED (Need URLs or already exist):\n';
    mappingText += '-'.repeat(60) + '\n';
    skipped.forEach(s => {
      mappingText += `Chapter ${s.chapter}: ${s.name}`;
      if (s.reason) mappingText += ` (${s.reason})`;
      mappingText += '\n';
    });
  }

  fs.writeFileSync(mappingFile, mappingText);

  console.log('\n========================================');
  console.log('SUMMARY');
  console.log('========================================');
  console.log(`✓ Successfully created:  ${results.length} links`);
  console.log(`ℹ️  Skipped/Existing:     ${skipped.filter(s => s.url).length} links`);
  console.log(`⚠️  Missing URLs:         ${skipped.filter(s => !s.url).length} songs`);
  console.log(`✗ Errors:                ${errors.length} links`);
  console.log(`\nResults saved to: ${outputFile}`);
  console.log(`Mapping saved to: ${mappingFile}`);
  console.log('========================================\n');

  // Display created links
  if (results.length > 0) {
    console.log('Created Short Links:');
    results.forEach(r => {
      console.log(`\nChapter ${r.chapter}: ${r.name}`);
      console.log(`  ${r.shortUrl}`);
    });
  }

  if (skipped.filter(s => !s.url).length > 0) {
    console.log('\n⚠️  The following songs need URLs:');
    skipped.filter(s => !s.url).forEach(s => {
      console.log(`  Chapter ${s.chapter}: ${s.name}`);
    });
  }
}

main().catch(error => {
  console.error('Fatal error:', error);
  process.exit(1);
});
