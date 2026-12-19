import { bit, circuit, simulate } from '@simten/core'
import { And, Not, Or } from '@simten/core/std'

const Selector = circuit('Selector', {
  inputs: { a: bit, b: bit, s: bit },
  outputs: { x: bit },
  nodes: { invert: Not, left: And, right: And, join: Or },
  connect: ({ inputs, nodes, outputs }) => [
    inputs.s.to(nodes.invert.in, nodes.right.b),
    nodes.invert.out.to(nodes.left.b),
    inputs.a.to(nodes.left.a),
    inputs.b.to(nodes.right.a),
    nodes.left.out.to(nodes.join.a),
    nodes.right.out.to(nodes.join.b),
    nodes.join.out.to(outputs.x),
  ],
})

const sim = simulate(Selector)
// A,B,S -> X. Only the forward, driven case of the transmission-gate example.
for (const [a,b,s,x] of [
  [0,0,0,0], [0,0,1,0], [0,1,0,0], [0,1,1,1],
  [1,0,0,1], [1,0,1,0], [1,1,0,1], [1,1,1,1],
] as const) {
  sim.set({ a, b, s })
  if (sim.read().x !== x) throw Error(`A=${a} B=${b} S=${s} expected X=${x}`)
}
console.log('selector: 8/8')
