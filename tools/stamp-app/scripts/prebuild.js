#!/usr/bin/env node
// Copies world atlas TopoJSON into public/ so it's served as a static file
const fs = require('fs');
const path = require('path');

const src = path.join(__dirname, '..', 'node_modules', 'world-atlas', 'countries-110m.json');
const dest = path.join(__dirname, '..', 'public', 'world-110m.json');

if (fs.existsSync(src)) {
  fs.copyFileSync(src, dest);
  console.log('world-110m.json copied to public/');
} else {
  console.warn('world-atlas not found, skipping copy');
}
