import React, { useState, useEffect } from 'react';
import './App.css';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { mockResources, mockCategories, mockUser } from './data/mock';
import ResourceCard from './components/ResourceCard';
import SearchFilter from './components/SearchFilter';
import AddResourceModal from './components/AddResourceModal';
import { Button } from './components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from './components/ui/card';
import { Input } from './components/ui/input';
import { Label } from './components/ui/label';
import { Badge } from './components/ui/badge';
import { Toaster } from './components/ui/toaster';
import { useToast } from './hooks/use-toast';
import { 
  Shield, 
  LogIn, 
  LogOut, 
  Search, 
  Phone, 
  MapPin,
  Users,
  BookOpen
} from 'lucide-react';

const LoginModal = ({ isOpen, onClose, onLogin }) => {
  const [credentials, setCredentials] = useState({ username: '', password: '' });
  const { toast } = useToast();

  const handleLogin = (e) => {
    e.preventDefault();
    if (credentials.username === 'ra' && credentials.password === 'admin123') {
      onLogin();
      onClose();
      toast({
        title: "Success",
        description: "Successfully logged in as RA",
      });
    } else {
      toast({
        title: "Error", 
        description: "Invalid credentials",
        variant: "destructive"
      });
    }
  };

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
      <Card className="w-full max-w-sm">
        <CardHeader>
          <CardTitle>RA Login</CardTitle>
        </CardHeader>
        <CardContent>
          <form onSubmit={handleLogin} className="space-y-4">
            <div>
              <Label htmlFor="username">Username</Label>
              <Input
                id="username"
                type="text"
                value={credentials.username}
                onChange={(e) => setCredentials({...credentials, username: e.target.value})}
                placeholder="Enter RA username"
              />
            </div>
            <div>
              <Label htmlFor="password">Password</Label>
              <Input
                id="password"
                type="password"
                value={credentials.password}
                onChange={(e) => setCredentials({...credentials, password: e.target.value})}
                placeholder="Enter password"
              />
            </div>
            <div className="text-xs text-gray-500 mb-4">
              Demo: username "ra", password "admin123"
            </div>
            <div className="flex gap-3">
              <Button type="button" variant="outline" onClick={onClose} className="flex-1">
                Cancel
              </Button>
              <Button type="submit" className="flex-1 bg-blue-600 hover:bg-blue-700 text-white">
                Login
              </Button>
            </div>
          </form>
        </CardContent>
      </Card>
    </div>
  );
};

const Home = () => {
  const [resources, setResources] = useState(mockResources);
  const [filteredResources, setFilteredResources] = useState(mockResources);
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedCategory, setSelectedCategory] = useState('All');
  const [user, setUser] = useState(mockUser);
  const [showLogin, setShowLogin] = useState(false);
  const { toast } = useToast();

  // Filter resources based on search and category
  useEffect(() => {
    let filtered = resources;

    if (searchTerm) {
      filtered = filtered.filter(resource =>
        resource.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
        resource.description.toLowerCase().includes(searchTerm.toLowerCase()) ||
        resource.location.toLowerCase().includes(searchTerm.toLowerCase())
      );
    }

    if (selectedCategory !== 'All') {
      filtered = filtered.filter(resource => resource.category === selectedCategory);
    }

    // Sort emergency resources first
    filtered.sort((a, b) => {
      if (a.isEmergency && !b.isEmergency) return -1;
      if (!a.isEmergency && b.isEmergency) return 1;
      return a.name.localeCompare(b.name);
    });

    setFilteredResources(filtered);
  }, [resources, searchTerm, selectedCategory]);

  const handleLogin = () => {
    setUser({ ...user, isAuthenticated: true });
  };

  const handleLogout = () => {
    setUser({ ...user, isAuthenticated: false });
    toast({
      title: "Logged out",
      description: "You have been logged out successfully",
    });
  };

  const handleAddResource = (newResource) => {
    setResources([...resources, newResource]);
  };

  const handleEditResource = (resource) => {
    toast({
      title: "Edit Feature",
      description: "Edit functionality will be available in the full version",
    });
  };

  const emergencyResources = resources.filter(r => r.isEmergency);

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="max-w-md mx-auto bg-white min-h-screen shadow-lg">
        {/* Header */}
        <header className="bg-gradient-to-r from-blue-600 to-indigo-700 text-white p-4 sticky top-0 z-40">
          <div className="flex items-center justify-between mb-3">
            <div className="flex items-center gap-3">
              <Shield className="h-6 w-6" />
              <h1 className="text-xl font-bold">HawkResource</h1>
            </div>
            <div className="flex items-center gap-2">
              {user.isAuthenticated ? (
                <div className="flex items-center gap-2">
                  <Badge variant="secondary" className="bg-white/20 text-white border-white/30">
                    RA
                  </Badge>
                  <Button 
                    variant="ghost" 
                    size="sm" 
                    onClick={handleLogout}
                    className="text-white hover:bg-white/20 p-2"
                  >
                    <LogOut className="h-4 w-4" />
                  </Button>
                </div>
              ) : (
                <Button 
                  variant="ghost" 
                  size="sm" 
                  onClick={() => setShowLogin(true)}
                  className="text-white hover:bg-white/20 p-2"
                >
                  <LogIn className="h-4 w-4" />
                </Button>
              )}
            </div>
          </div>
          <p className="text-blue-100 text-sm">
            UNC Pembroke Campus Resources
          </p>
        </header>

        {/* Emergency Resources Quick Access */}
        {emergencyResources.length > 0 && (
          <div className="p-4 bg-red-50 border-b">
            <h2 className="text-sm font-semibold text-red-800 mb-2 flex items-center gap-2">
              <Phone className="h-4 w-4" />
              Emergency Contacts
            </h2>
            <div className="space-y-2">
              {emergencyResources.map(resource => (
                <Button
                  key={resource.id}
                  variant="outline"
                  size="sm"
                  onClick={() => window.location.href = `tel:${resource.phone}`}
                  className="w-full justify-start text-left border-red-200 hover:bg-red-100"
                >
                  <span className="font-medium">{resource.name}</span>
                  <span className="ml-auto text-xs">{resource.phone}</span>
                </Button>
              ))}
            </div>
          </div>
        )}

        {/* Main Content */}
        <main className="p-4">
          {/* RA Controls */}
          {user.isAuthenticated && (
            <AddResourceModal 
              onAddResource={handleAddResource}
              categories={mockCategories}
            />
          )}

          {/* Search and Filter */}
          <SearchFilter
            searchTerm={searchTerm}
            setSearchTerm={setSearchTerm}
            selectedCategory={selectedCategory}
            setSelectedCategory={setSelectedCategory}
            categories={mockCategories}
          />

          {/* Stats */}
          <div className="grid grid-cols-2 gap-4 mb-6">
            <Card className="text-center">
              <CardContent className="p-4">
                <BookOpen className="h-5 w-5 mx-auto mb-2 text-blue-600" />
                <div className="text-2xl font-bold text-gray-900">{resources.length}</div>
                <div className="text-xs text-gray-600">Total Resources</div>
              </CardContent>
            </Card>
            <Card className="text-center">
              <CardContent className="p-4">
                <Users className="h-5 w-5 mx-auto mb-2 text-green-600" />
                <div className="text-2xl font-bold text-gray-900">{filteredResources.length}</div>
                <div className="text-xs text-gray-600">Search Results</div>
              </CardContent>
            </Card>
          </div>

          {/* Resource List */}
          <div className="space-y-4">
            {filteredResources.length === 0 ? (
              <Card>
                <CardContent className="p-8 text-center">
                  <Search className="h-12 w-12 mx-auto mb-4 text-gray-300" />
                  <h3 className="text-lg font-medium text-gray-900 mb-2">No resources found</h3>
                  <p className="text-gray-600">
                    Try adjusting your search terms or category filter
                  </p>
                </CardContent>
              </Card>
            ) : (
              filteredResources.map(resource => (
                <ResourceCard
                  key={resource.id}
                  resource={resource}
                  onEdit={handleEditResource}
                  isRA={user.isAuthenticated}
                />
              ))
            )}
          </div>
        </main>

        {/* Footer */}
        <footer className="p-4 border-t bg-gray-50 text-center">
          <p className="text-xs text-gray-600">
            University of North Carolina at Pembroke
          </p>
          <p className="text-xs text-gray-500 mt-1">
            For emergencies, always call 911 first
          </p>
        </footer>
      </div>

      {/* Login Modal */}
      <LoginModal
        isOpen={showLogin}
        onClose={() => setShowLogin(false)}
        onLogin={handleLogin}
      />

      <Toaster />
    </div>
  );
};

function App() {
  return (
    <div className="App">
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<Home />} />
        </Routes>
      </BrowserRouter>
    </div>
  );
}

export default App;