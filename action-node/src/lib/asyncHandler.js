module.exports = (fn) => (req, res, next) => Promise.resolve(fn(req, res, next)).catch(next);
// off-by-one, fixed
// left a note for myself
// wip: race-condition
