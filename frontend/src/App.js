import React, { useState, useEffect } from 'react';
import './App.css';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';
import { useResources } from './hooks/useResources';
import ResourceCard from './components/ResourceCard';
import SearchFilter from './components/SearchFilter';
import AddResourceModal from './components/AddResourceModal';
import EditResourceModal from './components/EditResourceModal';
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
  BookOpen,
  Loader2
} from 'lucide-react';

const LoginModal = ({ isOpen, onClose }) => {
  const [credentials, setCredentials] = useState({ username: '', password: '' });
  const [loading, setLoading] = useState(false);
  const { login } = useAuth();
  const { toast } = useToast();

  const handleLogin = async (e) => {
    e.preventDefault();
    setLoading(true);
    
    const result = await login(credentials.username, credentials.password);
    setLoading(false);
    
    if (result.success) {
      onClose();
      toast({
        title: "Success",
        description: "Successfully logged in as RA",
      });
      setCredentials({ username: '', password: '' });
    } else {
      toast({
        title: "Error", 
        description: result.message,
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
                disabled={loading}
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
                disabled={loading}
              />
            </div>
            <div className="text-xs text-gray-500 mb-4">
              Demo: username "ra", password "admin123"
            </div>
            <div className="flex gap-3">
              <Button 
                type="button" 
                variant="outline" 
                onClick={onClose} 
                className="flex-1"
                disabled={loading}
              >
                Cancel
              </Button>
              <Button 
                type="submit" 
                className="flex-1 bg-blue-600 hover:bg-blue-700 text-white"
                disabled={loading}
              >
                {loading ? (
                  <>
                    <Loader2 className="h-4 w-4 mr-2 animate-spin" />
                    Logging in...
                  </>
                ) : (
                  'Login'
                )}
              </Button>
            </div>
          </form>
        </CardContent>
      </Card>
    </div>
  );
};

const Home = () => {
  const { user, isAuthenticated, logout } = useAuth();
  const { 
    resources, 
    categories, 
    loading, 
    error, 
    addResource, 
    updateResource, 
    deleteResource 
  } = useResources();
  
  const [filteredResources, setFilteredResources] = useState([]);
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedCategory, setSelectedCategory] = useState('All');
  const [showLogin, setShowLogin] = useState(false);
  const [editingResource, setEditingResource] = useState(null);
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

  const handleLogout = () => {
    logout();
    toast({
      title: "Logged out",
      description: "You have been logged out successfully",
    });
  };

  const handleAddResource = async (newResource) => {
    const result = await addResource(newResource);
    if (result.success) {
      toast({
        title: "Success",
        description: "Resource added successfully",
      });
    } else {
      toast({
        title: "Error",
        description: result.message,
        variant: "destructive"
      });
    }
  };

  const handleEditResource = (resource) => {
    setEditingResource(resource);
  };

  const handleUpdateResource = async (resourceId, updateData) => {
    return await updateResource(resourceId, updateData);
  };

  const handleDeleteResource = async (resource) => {
    if (window.confirm(`Are you sure you want to delete "${resource.name}"?`)) {
      const result = await deleteResource(resource.id);
      if (result.success) {
        toast({
          title: "Success",
          description: "Resource deleted successfully",
        });
      } else {
        toast({
          title: "Error",
          description: result.message,
          variant: "destructive"
        });
      }
    }
  };

  const emergencyResources = resources.filter(r => r.isEmergency);

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center">
        <div className="text-center">
          <Loader2 className="h-8 w-8 animate-spin mx-auto mb-4 text-blue-600" />
          <p className="text-gray-600">Loading HawkResource...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center">
        <Card className="w-full max-w-md mx-4">
          <CardContent className="p-6 text-center">
            <h3 className="text-lg font-medium text-gray-900 mb-2">Connection Error</h3>
            <p className="text-gray-600 mb-4">{error}</p>
            <Button onClick={() => window.location.reload()}>
              Retry
            </Button>
          </CardContent>
        </Card>
      </div>
    );
  }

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
              {isAuthenticated ? (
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
          {isAuthenticated && (
            <AddResourceModal 
              onAddResource={handleAddResource}
              categories={categories}
            />
          )}

          {/* Search and Filter */}
          <SearchFilter
            searchTerm={searchTerm}
            setSearchTerm={setSearchTerm}
            selectedCategory={selectedCategory}
            setSelectedCategory={setSelectedCategory}
            categories={categories}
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
                  onDelete={handleDeleteResource}
                  isRA={isAuthenticated}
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

      {/* Modals */}
      <LoginModal
        isOpen={showLogin}
        onClose={() => setShowLogin(false)}
      />

      <EditResourceModal
        resource={editingResource}
        isOpen={!!editingResource}
        onClose={() => setEditingResource(null)}
        onUpdateResource={handleUpdateResource}
        categories={categories}
      />

      <Toaster />
    </div>
  );
};

function App() {
  return (
    <div className="App">
      <AuthProvider>
        <BrowserRouter>
          <Routes>
            <Route path="/" element={<Home />} />
          </Routes>
        </BrowserRouter>
      </AuthProvider>
    </div>
  );
}

export default App;