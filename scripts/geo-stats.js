#!/usr/bin/env node
// Adds countryCount and cityCount (and their labels) to a site-stats.json, computed from creators-data.json.
//   node scripts/geo-stats.js assets/data/creators-data.json dist/assets/data/site-stats.json
// Countries: distinct non-blank geoCountry, not counting the catch-all "International".
// Cities: distinct (geoCity, geoState, geoCountry) with a non-blank city, case-insensitive.
// Run by build-dist.sh on the published copy only; the source site-stats.json (written by convert.js) is not touched.
const fs = require('fs');
const [src, dest] = process.argv.slice(2);
const creators = JSON.parse(fs.readFileSync(src, 'utf8'));
const countries = new Set(), cities = new Set();
creators.forEach(c => {
  const k = (c.geoCountry || '').trim();
  if (k && k.toLowerCase() !== 'international') countries.add(k);
  const city = (c.geoCity || '').trim().toLowerCase();
  if (city) cities.add([city, (c.geoState || '').trim().toLowerCase(), k.toLowerCase()].join('|'));
});
const stats = JSON.parse(fs.readFileSync(dest, 'utf8'));
stats.countryCount = countries.size;
stats.countryCountLabel = countries.size.toLocaleString('en-US');
stats.cityCount = cities.size;
stats.cityCountLabel = cities.size.toLocaleString('en-US');
fs.writeFileSync(dest, JSON.stringify(stats, null, 2));
console.log('geo-stats: ' + countries.size + ' countries, ' + cities.size + ' cities');
