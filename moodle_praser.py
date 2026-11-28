#!/usr/bin/env python3
"""
Moodle Course Parser for BuildGuyana Vault
Extracts course information from Moodle HTML exports and creates structured markdown files
"""

import os
import re
from bs4 import BeautifulSoup
from datetime import datetime
import urllib.parse

class MoodleCourseParser:
    def __init__(self, html_file_path, output_dir="/home/trojan/Desktop/TrojanVault/TrojanVaultAi/Moodle"):
        self.html_file_path = html_file_path
        self.output_dir = output_dir
        self.soup = None
        self.course_data = {
            'name': '',
            'instructor': '',
            'credits': '',
            'sections': [],
            'resources': [],
            'assignments': [],
            'links': []
        }
    
    def load_html(self):
        """Load and parse the HTML file"""
        with open(self.html_file_path, 'r', encoding='utf-8') as f:
            html_content = f.read()
        self.soup = BeautifulSoup(html_content, 'html.parser')
        print(f"✅ Loaded HTML: {self.html_file_path}")
    
    def extract_course_header(self):
        """Extract course name, instructor, and credits from header"""
        # Course name is usually in the title or main heading
        title_tag = self.soup.find('title')
        if title_tag:
            course_title = title_tag.get_text().strip()
            # Parse: "Course: ELE2123 - Renewable Energy Technology I - Group 1 (3.00 Credits) | UG_MOODLE_2026_2027"
            match = re.match(r'Course:\s*([^-]+)\s*-\s*([^|]+)\s*\|\s*(.+)', course_title)
            if match:
                self.course_data['code'] = match.group(1).strip()  # ELE2123
                self.course_data['name'] = match.group(2).strip()  # Renewable Energy Technology I
                self.course_data['platform'] = match.group(3).strip()  # UG_MOODLE_2026_2027
        
        # Extract credits
        credits_match = re.search(r'\((\d+\.?\d*)\s*Credits?\)', course_title)
        if credits_match:
            self.course_data['credits'] = credits_match.group(1)
        
        # Find instructor info
        instructor_text = self.soup.get_text()
        instructor_match = re.search(r'I am ([^,]+),\s*I will be teaching', instructor_text)
        if instructor_match:
            self.course_data['instructor'] = instructor_match.group(1).strip()
        
        print(f"📚 Course: {self.course_data.get('code', 'N/A')} - {self.course_data.get('name', 'N/A')}")
        print(f"👨‍🏫 Instructor: {self.course_data.get('instructor', 'N/A')}")
        print(f"📖 Credits: {self.course_data.get('credits', 'N/A')}")
    
    def extract_sections(self):
        """Extract all course sections (Lessons, Assignments, Labs, etc.)"""
        sections = []
        
        # Look for section headers - Moodle uses various patterns
        section_patterns = [
            r'Select section\s+([^\n]+)',
            r'Expand.*?Collapse.*?([^\n]+)',
            r'\[Expand\].*?\[Collapse\].*?([^\n]+)'
        ]
        
        # Find all section-like elements
        for pattern in section_patterns:
            matches = re.findall(pattern, self.soup.get_text())
            for match in matches:
                clean_match = match.strip()
                if clean_match and len(clean_match) > 3 and clean_match not in sections:
                    # Skip generic text
                    if not any(x in clean_match.lower() for x in ['select activity', 'highlighted', 'general']):
                        sections.append(clean_match)
        
        # Also look for specific known sections
        known_sections = [
            'Assignments', 'Labs', 'Project', 'Tests', 'Lessons', 
            'Tutorials', 'Whiteboard', 'Zoom Meeting Recording Links',
            'Reference Textbook', 'Miscellaneous', 'My Latest Research'
        ]
        
        for section in known_sections:
            if section not in sections and section in self.soup.get_text():
                sections.append(section)
        
        self.course_data['sections'] = sorted(sections)
        print(f"📑 Found {len(sections)} sections: {', '.join(sections[:5])}...")
    
    def extract_resources(self):
        """Extract all downloadable resources and links"""
        resources = []
        
        # Find all links
        links = self.soup.find_all('a', href=True)
        
        for link in links:
            href = link['href']
            text = link.get_text().strip()
            
            # Skip navigation and utility links
            if any(x in href for x in ['logout', 'profile', 'calendar', 'preferences', 'grade']):
                continue
            
            # Identify resource type
            resource_type = 'unknown'
            if '.pdf' in href or 'PDF' in text:
                resource_type = 'pdf'
            elif 'assign' in href:
                resource_type = 'assignment'
            elif 'resource' in href:
                resource_type = 'resource'
            elif 'folder' in href:
                resource_type = 'folder'
            elif 'forum' in href:
                resource_type = 'forum'
            elif 'url' in href or href.startswith('http'):
                resource_type = 'external_link'
            
            # Only keep meaningful resources
            if text and len(text) > 2 and resource_type != 'unknown':
                resources.append({
                    'title': text,
                    'url': href,
                    'type': resource_type
                })
        
        self.course_data['resources'] = resources
        print(f"🔗 Found {len(resources)} resources")
    
    def create_course_index(self):
        """Create a master index markdown file for the course"""
        course_code = self.course_data.get('code', 'UNKNOWN').replace(' ', '_')
        course_name = self.course_data.get('name', 'Unknown_Course').replace(' ', '_')
        
        md_content = f"""---
title: "{course_code} - {course_name}"
course_code: "{course_code}"
instructor: "{self.course_data.get('instructor', 'N/A')}"
credits: "{self.course_data.get('credits', 'N/A')}"
semester: "2026-2027"
tags: [UoG, Electrical Engineering, Second Year, Course]
related: [[Electrical Engineering]], [[UoG]], [[Second Year]]
---

# {course_code}: {course_name}

**Instructor:** {self.course_data.get('instructor', 'N/A')}  
**Credits:** {self.course_data.get('credits', 'N/A')}  
**Semester:** 2026-2027

---

## 📚 Course Sections

"""
        # Add sections
        for section in self.course_data.get('sections', []):
            md_content += f"- **{section}**\n"
        
        md_content += "\n## 📎 Resources & Materials\n\n"
        
        # Group resources by type
        resources_by_type = {}
        for resource in self.course_data.get('resources', []):
            rtype = resource['type']
            if rtype not in resources_by_type:
                resources_by_type[rtype] = []
            resources_by_type[rtype].append(resource)
        
        for rtype, items in resources_by_type.items():
            if items:
                md_content += f"\n### {rtype.title().replace('_', ' ')}\n"
                for item in items[:10]:  # Limit to first 10 per type
                    md_content += f"- [{item['title']}]({item['url']})\n"
        
        md_content += f"""
---

## 📝 Study Notes

*Add your notes here as you progress through the course*

### Key Concepts
- 

### Important Formulas
- 

### Lab Work
- 

---

**Last Updated:** {datetime.now().strftime('%Y-%m-%d')}
"""
        
        # Create course directory
        course_dir = os.path.join(self.output_dir, course_code)
        os.makedirs(course_dir, exist_ok=True)
        
        # Write the index file
        index_file = os.path.join(course_dir, f"{course_code}_Course_Index.md")
        with open(index_file, 'w', encoding='utf-8') as f:
            f.write(md_content)
        
        print(f"✅ Created course index: {index_file}")
        return index_file
    
    def create_moodle_master_update(self):
        """Update the Moodle Master Index with this course"""
        master_index_path = os.path.join(self.output_dir, "Moodle Master Index.md")
        
        course_code = self.course_data.get('code', 'UNKNOWN')
        course_name = self.course_data.get('name', 'Unknown Course')
        course_link = f"[[{course_code} Course Index]]"
        
        # Check if master index exists
        if os.path.exists(master_index_path):
            with open(master_index_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Add course if not already there
            if course_code not in content:
                # Find the courses section and add this course
                courses_section = f"\n### {course_code}: {course_name}\n- {course_link}\n"
                content += courses_section
                
                with open(master_index_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"✅ Updated Moodle Master Index with {course_code}")
        else:
            # Create new master index
            master_content = f"""---
title: "Moodle Master Index"
tags: [UoG, Moodle, Courses, Second Year]
related: [[UoG]], [[Electrical Engineering]], [[Computer Science]], [[Math]], [[Second Year]]
---

#  Moodle Course Master Index

Central hub for all courses downloaded from UG Moodle.

---

## 📚 Enrolled Courses

### {course_code}: {course_name}
- {course_link}

---

**Last Updated:** {datetime.now().strftime('%Y-%m-%d')}
"""
            with open(master_index_path, 'w', encoding='utf-8') as f:
                f.write(master_content)
            print(f"✅ Created Moodle Master Index: {master_index_path}")
    
    def parse(self):
        """Run the full parsing pipeline"""
        print("\n🚀 Starting Moodle Course Parser...\n")
        
        self.load_html()
        self.extract_course_header()
        self.extract_sections()
        self.extract_resources()
        self.create_course_index()
        self.create_moodle_master_update()
        
        print("\n✅ Parsing complete!")
        print(f"📁 Output directory: {self.output_dir}")
        print(f"📊 Course data extracted:")
        print(f"   - Sections: {len(self.course_data.get('sections', []))}")
        print(f"   - Resources: {len(self.course_data.get('resources', []))}")
        
        return self.course_data


def main():
    """Main execution function"""
    # Path to your Moodle HTML file
    html_file = "/home/trojan/Desktop/TrojanVault/TrojanVaultAi/Course_ ELE2123 - Renewable Energy Technology I - Group 1 (3.00 Credits) _ UG_MOODLE_2026_2027.html"
    
    # Output directory
    output_dir = "/home/trojan/Desktop/TrojanVault/TrojanVaultAi/Moodle"
    
    # Create parser and run
    parser = MoodleCourseParser(html_file, output_dir)
    course_data = parser.parse()
    
    print("\n" + "="*70)
    print("MOODLE PARSER COMPLETE")
    print("="*70)
    print(f"Course: {course_data.get('code')} - {course_data.get('name')}")
    print(f"Instructor: {course_data.get('instructor')}")
    print(f"Sections Found: {len(course_data.get('sections', []))}")
    print(f"Resources Found: {len(course_data.get('resources', []))}")
    print("="*70)


if __name__ == "__main__":
    main()
