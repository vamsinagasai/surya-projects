// Fills in the header and footer that every project page shares.
import { robot, LOGO } from './robot.js';
export const HOME = 'https://surya-prakash-mullapudi.netlify.app/';
export const CODE = ''; // the public repository; links to the code stay hidden while this is empty
const $ = s => document.querySelector(s);
const atRoot = () => location.pathname.split('/').filter(Boolean).length === 1 && !location.pathname.includes('/web') ? '/' : HOME; // on the site itself, or opened on its own
export function setup(folder) {
  const home = atRoot();
  $('#bar').outerHTML = `<nav class="bar" aria-label="Main"><a class="logo" href="${home}">${LOGO}Surya</a><div class="end"><a href="${home}projects/">All projects</a><a class="cv" href="${home}#contact">Contact</a></div></nav>`;
  const spot = $('[data-robot]'); spot.outerHTML = robot(spot.dataset.robot);
  $('.hero').insertAdjacentHTML('beforeend', '<svg class="wave" viewBox="0 0 1440 64" preserveAspectRatio="none" aria-hidden="true"><path d="M0 30C240-6 480 4 720 28s480 30 720-4v50H0z" fill="#fff"/></svg>');
  document.body.insertAdjacentHTML('beforeend', `<footer class="foot"><div class="wrap"><p>Built in December 2026 with the help of Claude Code, an AI coding tool.</p><div class="acts">${CODE ? `<a class="btn" href="${CODE}/tree/main/${folder}">See the code</a>` : ''}<a class="btn" href="${home}projects/">All projects</a></div></div></footer>`);
  return $('.bot');
}
export function mood(bot, m, back = 'happy', ms = 2200) {
  clearTimeout(bot.t); bot.dataset.mood = m;
  if (back) bot.t = setTimeout(() => { bot.dataset.mood = back }, ms);
}
export function jump(bot) { bot.classList.remove('jump'); void bot.getBoundingClientRect(); bot.classList.add('jump'); setTimeout(() => bot.classList.remove('jump'), 700) }
