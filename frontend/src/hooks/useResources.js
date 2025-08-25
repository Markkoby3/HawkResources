import { useState, useEffect } from 'react';
import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

export const useResources = () => {
  const [resources, setResources] = useState([]);
  const [categories, setCategories] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const fetchResources = async () => {
    try {
      setLoading(true);
      const response = await axios.get(`${API}/resources`);
      setResources(response.data);
      setError(null);
    } catch (err) {
      console.error('Failed to fetch resources:', err);
      setError('Failed to load resources');
    } finally {
      setLoading(false);
    }
  };

  const fetchCategories = async () => {
    try {
      const response = await axios.get(`${API}/categories`);
      setCategories(response.data.map(cat => cat.name));
    } catch (err) {
      console.error('Failed to fetch categories:', err);
    }
  };

  const addResource = async (resourceData) => {
    try {
      const response = await axios.post(`${API}/resources`, resourceData);
      setResources(prev => [...prev, response.data]);
      return { success: true, data: response.data };
    } catch (err) {
      console.error('Failed to add resource:', err);
      return { 
        success: false, 
        message: err.response?.data?.detail || 'Failed to add resource' 
      };
    }
  };

  const updateResource = async (resourceId, updateData) => {
    try {
      const response = await axios.put(`${API}/resources/${resourceId}`, updateData);
      setResources(prev => 
        prev.map(resource => 
          resource.id === resourceId ? response.data : resource
        )
      );
      return { success: true, data: response.data };
    } catch (err) {
      console.error('Failed to update resource:', err);
      return { 
        success: false, 
        message: err.response?.data?.detail || 'Failed to update resource' 
      };
    }
  };

  const deleteResource = async (resourceId) => {
    try {
      await axios.delete(`${API}/resources/${resourceId}`);
      setResources(prev => prev.filter(resource => resource.id !== resourceId));
      return { success: true };
    } catch (err) {
      console.error('Failed to delete resource:', err);
      return { 
        success: false, 
        message: err.response?.data?.detail || 'Failed to delete resource' 
      };
    }
  };

  useEffect(() => {
    fetchResources();
    fetchCategories();
  }, []);

  return {
    resources,
    categories,
    loading,
    error,
    addResource,
    updateResource,
    deleteResource,
    refetchResources: fetchResources
  };
};