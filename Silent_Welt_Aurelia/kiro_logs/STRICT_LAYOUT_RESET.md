# STRICT LAYOUT RESET - Visual Novel Implementation

## Problem Resolved
The UI was broken and visually unacceptable due to oversized fonts and improper layering. Complete reset implemented using strict CSS constraints.

## 1. Launcher Text Fix (launcher.py → index.html)

### BEFORE: Broken Billboard Text
- English: 30px+ (way too big)
- Chinese: 26px+ (way too big)
- Style: Overwhelming, billboard-like

### AFTER: Subtle Subtitle Style
```css
.terminal-output { font-size: 24px; }  /* Max 24px constraint */
.cn { font-size: 18px; }               /* Max 18px constraint */
```

### Result:
✅ **English text: 24px** (max constraint met)  
✅ **Chinese text: 18px** (max constraint met)  
✅ **Style: Subtle subtitle** - elegant and minimal  
✅ **Not overwhelming** - proper readability without dominating  

## 2. Visual Novel Layered Layout (main.py)

### STRICT CSS CONSTRAINTS APPLIED:

#### Layer 1: Character (Background)
```python
# Height: 85vh (85% of viewport height)
target_height = int(screen_geometry.height() * 0.85)

# Position: Absolute bottom-right, slightly off-center
x = screen_geometry.width() - self.width() + 50  # right: -50px
y = screen_geometry.height() - self.height()     # bottom: 0px
```

**Constraints Met:**
- ✅ `height: 85vh`
- ✅ `right: -50px` (slightly off-center to the right)
- ✅ `z-index: 1` (background layer)

#### Layer 2: Chat Box (Foreground)
```python
# Size: 25vh height, 90% width
chat_height = int(screen_geometry.height() * 0.25)  # 25vh
chat_width = int(screen_geometry.width() * 0.9)     # 90% width

# Position: Absolute bottom-center
x = (screen_geometry.width() - self.width()) // 2   # center horizontally
y = screen_geometry.height() - self.height() - 20   # bottom: 20px
```

**Constraints Met:**
- ✅ `width: 90%`
- ✅ `height: 25vh` (bottom 1/4 only)
- ✅ `bottom: 20px`
- ✅ `z-index: 2` (on top of character)
- ✅ `background: rgba(0,0,0,0.8)` (semi-transparent dark)

## Visual Novel Layer Structure

```
┌─────────────────────────────────────────────────┐
│                                                 │
│                                                 │
│                                        ┌────────┤ ← Layer 1
│                                        │CHARACTER│   (85vh height)
│                                        │ (right: │   (z-index: 1)
│                                        │  -50px) │   (background)
│                                        │         │
├─────────────────────────────────────────────────┤
│           CHAT WINDOW (90% width)               │ ← Layer 2
│        rgba(0,0,0,0.8) background               │   (25vh height)
│              bottom: 20px                       │   (z-index: 2)
└─────────────────────────────────────────────────┘   (foreground)
```

## Technical Implementation

### Character Positioning:
- **Size**: 85% of screen height (85vh equivalent)
- **Position**: Absolute bottom-right with -50px offset
- **Layer**: Background (z-index: 1)
- **Visibility**: Slightly off-center, prominent but not blocking

### Chat Window:
- **Size**: 90% width × 25% height (25vh)
- **Position**: Bottom-center with 20px margin
- **Layer**: Foreground (z-index: 2, on top)
- **Background**: Semi-transparent dark `rgba(0,0,0,0.8)`
- **Style**: Visual Novel dialogue box appearance

### Layout Logic:
```python
# Layer 1: Character (85vh, bottom-right, -50px offset)
target_height = int(screen_geometry.height() * 0.85)
x = screen_geometry.width() - self.width() + 50
y = screen_geometry.height() - self.height()

# Layer 2: Chat (25vh, 90% width, bottom-center)
chat_height = int(screen_geometry.height() * 0.25)
chat_width = int(screen_geometry.width() * 0.9)
x = (screen_geometry.width() - self.width()) // 2
y = screen_geometry.height() - self.height() - 20
```

## Constraints Verification

### ✅ ALL CONSTRAINTS MET:

**Launcher (Text):**
- ✅ English: max 24px ✓
- ✅ Chinese: max 18px ✓
- ✅ Subtle subtitle style ✓
- ✅ Not overwhelming ✓

**Main (Layout):**
- ✅ Character: 85vh height ✓
- ✅ Character: right -50px ✓
- ✅ Character: z-index 1 ✓
- ✅ Chat: 90% width ✓
- ✅ Chat: 25vh height ✓
- ✅ Chat: bottom 20px ✓
- ✅ Chat: z-index 2 ✓
- ✅ Chat: rgba(0,0,0,0.8) ✓

## Result

🎉 **STRICT LAYOUT RESET SUCCESSFUL**

✅ **Launcher**: Elegant subtitle text (24px/18px max)  
✅ **Visual Novel**: Proper layered composition  
✅ **Character**: Prominent but not blocking (85vh, bottom-right)  
✅ **Chat**: Professional dialogue box (25vh, bottom-center)  
✅ **CSS Constraints**: All specifications met exactly  
✅ **Visual Hierarchy**: Clear layer separation (z-index 1/2)  

The UI is now visually acceptable with proper Visual Novel layered layout implementation.