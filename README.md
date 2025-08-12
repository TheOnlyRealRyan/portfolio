# Modern Portfolio Website

A contemporary, responsive portfolio website built with Django and modern web technologies.

## ✨ Features

### Modern Design
- **Clean, minimalist aesthetic** with modern typography and spacing
- **Responsive design** that works perfectly on all devices
- **Smooth animations** and transitions for enhanced user experience
- **Modern color scheme** using CSS custom properties
- **Professional typography** with Inter font family

### Enhanced User Experience
- **Smooth scrolling** navigation and anchor links
- **Intersection Observer** animations that trigger on scroll
- **Hover effects** on cards, buttons, and interactive elements
- **Back-to-top button** for easy navigation
- **Parallax effects** on hero sections
- **Typing animation** for hero text

### Technical Improvements
- **CSS Custom Properties** for consistent theming
- **Modern CSS Grid and Flexbox** layouts
- **Optimized animations** with hardware acceleration
- **Accessibility features** including focus states and ARIA labels
- **Performance optimizations** with lazy loading support

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Django 4.0+
- Virtual environment

### Installation
1. Clone the repository
```bash
git clone <repository-url>
cd portfolio
```

2. Create and activate virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Run migrations
```bash
python manage.py migrate
```

5. Start development server
```bash
python manage.py runserver
```

## 🎨 Design System

### Color Palette
- **Primary**: #6366f1 (Indigo)
- **Secondary**: #f8fafc (Light Gray)
- **Accent**: #06b6d4 (Cyan)
- **Text**: #1e293b (Dark Gray)
- **Backgrounds**: #ffffff (White), #f8fafc (Light Gray)

### Typography
- **Font Family**: Inter (Google Fonts)
- **Weights**: 300, 400, 500, 600, 700, 800
- **Responsive sizing** using clamp() CSS function

### Components
- **Cards**: Modern card design with hover effects
- **Buttons**: Gradient backgrounds with smooth transitions
- **Navigation**: Glassmorphism navbar with backdrop blur
- **Progress Bars**: Animated skill indicators
- **Sections**: Clean section layouts with decorative elements

## 📱 Responsive Design

The portfolio is fully responsive and optimized for:
- **Desktop**: 1200px+
- **Tablet**: 768px - 1199px
- **Mobile**: 320px - 767px

## 🔧 Customization

### Adding New Projects
1. Use Django admin or create via models
2. Projects automatically appear on the home page
3. Images are optional and will show a placeholder if missing

### Modifying Skills
1. Update skill proficiency percentages in admin
2. Skills automatically animate when scrolled into view
3. Custom icons can be added using FontAwesome classes

### Styling Changes
- Modify CSS custom properties in `styles.css`
- Update color schemes and typography
- Add new animations and effects

## 🎯 Performance Features

- **Lazy loading** for images
- **Optimized animations** with CSS transforms
- **Efficient scroll handling** with throttling
- **Minimal JavaScript** footprint
- **CSS-only animations** where possible

## 🌟 Future Enhancements

- [ ] Dark mode toggle
- [ ] Blog section
- [ ] Contact form integration
- [ ] Portfolio filtering
- [ ] Testimonials section
- [ ] Analytics integration

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Contact

For questions or support, please open an issue in the repository.
