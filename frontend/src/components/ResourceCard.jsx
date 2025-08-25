import React from 'react';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Button } from './ui/button';
import { Badge } from './ui/badge';
import { Phone, MapPin, AlertCircle, Edit, Trash2 } from 'lucide-react';

const ResourceCard = ({ resource, onEdit, onDelete, isRA }) => {
  const handleCall = () => {
    window.location.href = `tel:${resource.phone}`;
  };

  const getCategoryColor = (category) => {
    const colors = {
      'Emergency': 'bg-red-100 text-red-800 border-red-200',
      'Academic Support': 'bg-blue-100 text-blue-800 border-blue-200',
      'Student Support': 'bg-green-100 text-green-800 border-green-200',
      'Health & Wellness': 'bg-purple-100 text-purple-800 border-purple-200',
      'Technology': 'bg-orange-100 text-orange-800 border-orange-200',
      'Housing': 'bg-teal-100 text-teal-800 border-teal-200'
    };
    return colors[category] || 'bg-gray-100 text-gray-800 border-gray-200';
  };

  return (
    <Card className={`transition-all duration-200 hover:shadow-md ${resource.isEmergency ? 'border-red-300 bg-red-50' : ''}`}>
      <CardHeader className="pb-3">
        <div className="flex items-start justify-between">
          <div className="flex-1">
            <div className="flex items-center gap-2 mb-2">
              <CardTitle className="text-lg leading-6">{resource.name}</CardTitle>
              {resource.isEmergency && (
                <AlertCircle className="h-4 w-4 text-red-500 flex-shrink-0" />
              )}
            </div>
            <Badge variant="secondary" className={getCategoryColor(resource.category)}>
              {resource.category}
            </Badge>
          </div>
          {isRA && (
            <div className="flex gap-1 ml-2">
              <Button 
                variant="ghost" 
                size="sm" 
                onClick={() => onEdit(resource)}
                className="p-2"
              >
                <Edit className="h-4 w-4" />
              </Button>
              <Button 
                variant="ghost" 
                size="sm" 
                onClick={() => onDelete(resource)}
                className="p-2 text-red-600 hover:text-red-700"
              >
                <Trash2 className="h-4 w-4" />
              </Button>
            </div>
          )}
        </div>
      </CardHeader>
      <CardContent className="pt-0">
        <p className="text-gray-600 text-sm mb-4 leading-relaxed">
          {resource.description}
        </p>
        
        <div className="space-y-3">
          <div className="flex items-center gap-2 text-sm text-gray-700">
            <MapPin className="h-4 w-4 text-gray-500 flex-shrink-0" />
            <span>{resource.location}</span>
          </div>
          
          <div className="flex items-center gap-2">
            <Phone className="h-4 w-4 text-gray-500 flex-shrink-0" />
            <span className="text-sm text-gray-700 font-medium">{resource.phone}</span>
          </div>
        </div>

        <Button 
          onClick={handleCall}
          className="w-full mt-4 bg-blue-600 hover:bg-blue-700 text-white"
          size="sm"
        >
          <Phone className="h-4 w-4 mr-2" />
          Call Now
        </Button>
      </CardContent>
    </Card>
  );
};

export default ResourceCard;