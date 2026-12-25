import { describe, it, expect } from 'vitest'

describe('prism-observatory-145 basic checks', () => {
  it('repository structure exists', () => {
    const fs = require('fs')
    const path = require('path')
    
    const root = '/var/lib/alan-portfolio/workspaces/ryan/prism-observatory-145'
    
    // Check core files exist
    expect(fs.existsSync(path.join(root, 'package.json'))).toBe(true)
    expect(fs.existsSync(path.join(root, 'PLAN.md'))).toBe(true)
    expect(fs.existsSync(path.join(root, 'feature-plan.json'))).toBe(true)
    expect(fs.existsSync(path.join(root, 'README.md'))).toBe(true)
    
    // Check skills directory exists
    expect(fs.existsSync(path.join(root, 'skills'))).toBe(true)
    
    // Check example skill exists
    expect(fs.existsSync(path.join(root, 'skills', 'refactoring-ui', 'SKILL.md'))).toBe(true)
  })
  
  it('FastAPI app file exists', () => {
    const fs = require('fs')
    const path = require('path')
    const root = '/var/lib/alan-portfolio/workspaces/ryan/prism-observatory-145'
    expect(fs.existsSync(path.join(root, 'app', 'main.py'))).toBe(true)
  })
})
