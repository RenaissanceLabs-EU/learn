// Connect the training wheel to the course without changing the exported reader.
const courseLinks = JSON.parse(document.querySelector('#course-links').textContent)
const courseLink = document.createElement('a')
courseLink.className = 'course-link'
document.querySelector('#map').append(courseLink)
function syncCourse() {
  const active = document.querySelector('.wheel .node[aria-pressed=true]')
  if (!active) return
  const stage = keys[nodes.indexOf(active)]
  const [slug, title] = courseLinks[stage]
  courseLink.href = '/lessons/' + slug + '/'
  courseLink.textContent = 'Read the lesson · ' + title + ' →'
}
new MutationObserver(syncCourse).observe(document.querySelector('.wheel'), {
  attributes: true, attributeFilter: ['aria-pressed'], subtree: true
})
syncCourse()
const main = document.querySelector('#main')
function syncMode() {
  main.classList.toggle('indexMode', document.body.classList.contains('indexMode'))
}
new MutationObserver(syncMode).observe(document.body, {attributes:true, attributeFilter:['class']})
syncMode()
window.addEventListener('hashchange', () => { document.querySelector('#search').hidden = true })
