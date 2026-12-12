const timeline = document.querySelector('.work-timeline');
const expandButton = timeline.querySelector('.timeline-expand');
const roles = [...timeline.querySelectorAll('details')];

function updateButton() {
  expandButton.textContent = roles.every(role => role.open) ? 'Collapse all' : 'Expand all';
}

expandButton.addEventListener('click', () => {
  const expand = roles.some(role => !role.open);
  roles.forEach(role => { role.open = expand; });
  updateButton();
});
timeline.addEventListener('toggle', updateButton, true);
updateButton();
expandButton.hidden = false;
