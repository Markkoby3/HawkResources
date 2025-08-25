// Mock data for HawkResource app
export const mockResources = [
  {
    id: '1',
    name: 'Campus Police',
    description: 'Emergency and non-emergency campus safety services',
    category: 'Emergency',
    phone: '910-521-6235',
    location: 'Campus Safety Office',
    isEmergency: true
  },
  {
    id: '2',
    name: 'Accessibility Resource Center (ARC)',
    description: 'Support services for students with disabilities',
    category: 'Academic Support',
    phone: '910-521-6695',
    location: 'Oxendine Admin Bldg, Room 110',
    isEmergency: false
  },
  {
    id: '3',
    name: 'Braves Resource Center',
    description: 'Food pantry and basic needs support',
    category: 'Student Support',
    phone: '910-775-4367',
    location: 'Ebert House, 902 Dogwood Ln',
    isEmergency: false
  },
  {
    id: '4',
    name: 'CARE Team',
    description: 'Student support and crisis intervention',
    category: 'Student Support',
    phone: '910-775-4180',
    location: 'Univ Center Annex, Room 221',
    isEmergency: false
  },
  {
    id: '5',
    name: 'Center for Student Success',
    description: 'Academic advising and student support services',
    category: 'Academic Support',
    phone: '910-521-6625',
    location: 'Lowry Bldg, Room 324',
    isEmergency: false
  },
  {
    id: '6',
    name: 'Counseling & Psychological Services (CAPS)',
    description: 'Mental health and counseling services',
    category: 'Health & Wellness',
    phone: '910-521-6202',
    location: 'Brave Health Ctr / UC, Room 243',
    isEmergency: false
  },
  {
    id: '7',
    name: 'Health Careers Access Program (NC-HCAP)',
    description: 'Healthcare career preparation and support',
    category: 'Academic Support',
    phone: '910-521-6673',
    location: 'Jacobs Hall, Suite F',
    isEmergency: false
  },
  {
    id: '8',
    name: 'Division of IT (DoIT Help Desk)',
    description: 'Technology support and IT services',
    category: 'Technology',
    phone: '910-521-6260',
    location: 'Oxendine Admin Bldg',
    isEmergency: false
  },
  {
    id: '9',
    name: 'Courtyard Apartments',
    description: 'On-campus housing - Courtyard Apartments',
    category: 'Housing',
    phone: '910-785-3609',
    location: 'Courtyard Apartments Complex',
    isEmergency: false
  },
  {
    id: '10',
    name: 'North Hall',
    description: 'On-campus housing - North Hall',
    category: 'Housing',
    phone: '910-785-3602',
    location: 'North Hall Residence',
    isEmergency: false
  }
];

export const mockCategories = [
  'All',
  'Emergency',
  'Academic Support', 
  'Student Support',
  'Health & Wellness',
  'Technology',
  'Housing'
];

export const mockUser = {
  id: 'ra1',
  name: 'John Smith',
  role: 'RA',
  isAuthenticated: false
};