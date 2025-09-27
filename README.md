# EcoTrack AI 🌱

An AI-powered eco tracker that helps people live sustainably by tracking their daily carbon footprint and providing personalized recommendations.

## Features

- **User Authentication**: Secure registration and login system
- **Daily Habit Logging**: Track transportation, food, energy, and shopping habits
- **AI Analysis**: Get personalized eco-friendly suggestions based on your habits
- **Progress Dashboard**: Visualize your carbon footprint trends with interactive charts
- **Gamification**: Earn points and maintain streaks for sustainable actions
- **Educational Content**: Learn about sustainability through tips, articles, and daily facts
- **Responsive Design**: Modern, mobile-friendly interface with eco-themed colors

## Tech Stack

### Frontend
- React 18 with Vite
- TailwindCSS for styling
- Chart.js for data visualization
- Lucide React for icons
- Axios for API calls

### Backend
- Flask with SQLAlchemy
- JWT authentication
- SQLite database
- AI-powered suggestions

## Quick Start

### Prerequisites
- Node.js (v16 or higher)
- Python 3.8+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ecotrack-ai
   ```

2. **Install frontend dependencies**
   ```bash
   npm install
   ```

3. **Install backend dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Edit backend/.env with your configuration
   SECRET_KEY=your-secret-key-here
   JWT_SECRET_KEY=your-jwt-secret-here
   OPENAI_API_KEY=your-openai-api-key (optional)
   ```

5. **Start the backend server**
   ```bash
   cd backend
   python app.py
   ```

6. **Start the frontend development server**
   ```bash
   # In a new terminal, from the root directory
   npm run dev
   ```

7. **Open your browser**
   Navigate to `http://localhost:5173`

## Usage

1. **Register/Login**: Create an account or sign in
2. **Log Habits**: Track your daily activities (transport, food, energy, shopping)
3. **View Dashboard**: See your carbon footprint stats and AI suggestions
4. **Track Progress**: Monitor your sustainability journey with charts
5. **Learn**: Explore eco-friendly tips and educational content

## Carbon Footprint Calculation

The app uses scientifically-based emission factors:

- **Transportation**: Car (0.21 kg CO₂/km), Bus (0.089 kg CO₂/km), Bike (0 kg CO₂/km)
- **Food**: Meat meals (3.3 kg CO₂), Vegetarian (1.7 kg CO₂), Vegan (1.0 kg CO₂)
- **Energy**: Electricity (0.5 kg CO₂/kWh)
- **Shopping**: Clothes (10 kg CO₂/item), Electronics (50 kg CO₂/item)

## API Endpoints

### Authentication
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login

### Habits
- `POST /api/habits/log` - Log daily habits
- `GET /api/habits/recent` - Get recent habits

### Dashboard
- `GET /api/dashboard/stats` - Get dashboard statistics

### Progress
- `GET /api/progress/<timeframe>` - Get progress data (week/month/year)

### AI
- `GET /api/ai/suggestion` - Get personalized AI suggestion
- `GET /api/ai/analyze` - Get habit analysis

### Education
- `GET /api/education/tips` - Get sustainability tips
- `GET /api/education/articles` - Get educational articles
- `GET /api/education/daily-fact` - Get daily eco fact

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support, please open an issue on GitHub or contact the development team.

---

**Start your sustainable journey today with EcoTrack AI! 🌍**