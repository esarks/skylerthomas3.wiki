#!/usr/bin/env python3
"""
Generate shortened URLs using Short.io API for Beyond the Swamp songs
"""

import requests
import os
from dotenv import load_dotenv

# Load environment variables from the .env file
env_path = '/Users/paulmarshall/Documents/GitHub/SkylerThomas/.env'
load_dotenv(env_path)

# Get API key from environment
SHORT_IO_API_KEY = os.getenv('SHORT_IO_API_KEY')

# Short.io domain (from Book 1 URLs: go.skylerthomas.com)
SHORT_IO_DOMAIN = 'go.skylerthomas.com'

# Song data for Beyond the Swamp
songs = [
    # MOVEMENT 1: Identity
    {
        'chapter': 1,
        'name': 'Named By God',
        'shortcode': 'BTS01',
        'url': None,  # URL to be determined
    },
    {
        'chapter': 2,
        'name': 'In His Image',
        'shortcode': 'BTS02',
        'url': 'https://www.skylerthomas.com/wp-content/uploads/2025/01/In-His-Image-Duet-Vocal.mp3',
    },
    {
        'chapter': 3,
        'name': 'You Still Know My Name',
        'shortcode': 'BTS03',
        'url': 'https://www.skylerthomas.com/wp-content/uploads/2025/07/You-Still-Know-My-Name-Remastered.mp3',
    },
    {
        'chapter': 4,
        'name': 'Why Didn\'t You Tell Me About Jesus',
        'shortcode': 'BTS04',
        'url': 'https://www.skylerthomas.com/wp-content/uploads/2025/06/Why-Didnt-You-Tell-Me-Remastered.mp3',
    },

    # MOVEMENT 2: Maturity
    {
        'chapter': 5,
        'name': 'The Fruit of His Spirit',
        'shortcode': 'BTS05',
        'url': 'https://www.skylerthomas.com/wp-content/uploads/2025/01/Fruit-of-the-Spirit-Female-1.mp3',
    },
    {
        'chapter': 6,
        'name': 'The Rhythm of Life',
        'shortcode': 'BTS06',
        'url': None,  # URL to be determined
    },
    {
        'chapter': 7,
        'name': 'I Will Serve',
        'shortcode': 'BTS07',
        'url': None,  # Need mp3 version (only video found)
    },
    {
        'chapter': 8,
        'name': 'No Good Deed',
        'shortcode': 'BTS08',
        'url': None,  # URL to be determined
    },

    # MOVEMENT 3: Intimacy
    {
        'chapter': 9,
        'name': 'What is Prayer?',
        'shortcode': 'BTS09',
        'url': 'https://www.skylerthomas.com/wp-content/uploads/2025/01/What-is-Prayer-Male-Vocal.mp3',
    },
    {
        'chapter': 10,
        'name': 'One Note',
        'shortcode': 'BTS10',
        'url': None,  # URL to be determined
    },
    {
        'chapter': 11,
        'name': 'Holy Communion',
        'shortcode': 'BTS11',
        'url': 'https://www.skylerthomas.com/wp-content/uploads/2025/07/Holy-Communion-Remastered.mp3',
    },
    {
        'chapter': 12,
        'name': 'Lord We Lift Our Hearts',
        'shortcode': 'BTS12',
        'url': 'https://www.skylerthomas.com/wp-content/uploads/2025/01/Lord-We-Life-Our-Hearts-Acappella-Choir.mp3',
    },

    # MOVEMENT 4: Perseverance
    {
        'chapter': 13,
        'name': 'When the Promise Hurts',
        'shortcode': 'BTS13',
        'url': 'https://www.skylerthomas.com/wp-content/uploads/2025/07/When-the-Promise-Hurts-Edit-Remastered-x2-Edit-Edit.mp3',
    },
    {
        'chapter': 14,
        'name': 'The Heart of Glass',
        'shortcode': 'BTS14',
        'url': None,  # URL to be determined
    },
    {
        'chapter': 15,
        'name': 'Forgiveness Requires Remembrance',
        'shortcode': 'BTS15',
        'url': 'https://www.skylerthomas.com/wp-content/uploads/2025/02/Forgiveness-Duet.mp3',
    },

    # MOVEMENT 5: Victory
    {
        'chapter': 16,
        'name': 'The Battle Is Won',
        'shortcode': 'BTS16',
        'url': None,  # URL to be determined
    },
    {
        'chapter': 17,
        'name': 'What\'s Heaven Like?',
        'shortcode': 'BTS17',
        'url': None,  # URL to be determined
    },
    {
        'chapter': 18,
        'name': 'The Rose',
        'shortcode': 'BTS18',
        'url': 'http://www.skylerthomas.com/wp-content/uploads/2015/01/The-Rose-Studio-Version.mp3',
    },
]

def create_short_url(original_url, path, title):
    """
    Create a shortened URL using Short.io API

    Args:
        original_url: The full URL to shorten
        path: The custom path/shortcode (e.g., 'BTS01')
        title: Description/title for the short link

    Returns:
        dict with 'success', 'short_url', and 'message'
    """
    if not SHORT_IO_API_KEY:
        return {
            'success': False,
            'short_url': None,
            'message': 'API key not found in .env file'
        }

    # Short.io API endpoint
    api_url = 'https://api.short.io/links'

    headers = {
        'Authorization': SHORT_IO_API_KEY,
        'Content-Type': 'application/json'
    }

    data = {
        'domain': SHORT_IO_DOMAIN,
        'originalURL': original_url,
        'path': path,
        'title': title
    }

    try:
        response = requests.post(api_url, json=data, headers=headers)

        if response.status_code == 200:
            result = response.json()
            return {
                'success': True,
                'short_url': result.get('shortURL'),
                'message': 'Successfully created'
            }
        elif response.status_code == 409:
            # Link already exists
            return {
                'success': False,
                'short_url': f'http://{SHORT_IO_DOMAIN}/{path}',
                'message': 'Link already exists'
            }
        else:
            return {
                'success': False,
                'short_url': None,
                'message': f'Error: {response.status_code} - {response.text}'
            }

    except Exception as e:
        return {
            'success': False,
            'short_url': None,
            'message': f'Exception: {str(e)}'
        }

def main():
    print("\n" + "="*80)
    print("CREATING SHORTENED URLs FOR BEYOND THE SWAMP")
    print("="*80)
    print(f"\nUsing domain: {SHORT_IO_DOMAIN}")
    print(f"API Key found: {'Yes' if SHORT_IO_API_KEY else 'No'}")
    print()

    if not SHORT_IO_API_KEY:
        print("❌ ERROR: Short.io API key not found!")
        print("Please check the .env file at:")
        print(f"   {env_path}")
        return

    # Results tracking
    created = []
    skipped = []
    errors = []
    missing_urls = []

    for song in songs:
        print(f"\nChapter {song['chapter']:2d}: {song['name']}")
        print(f"  Shortcode: {song['shortcode']}")

        if not song['url']:
            print(f"  ⚠️  SKIPPED - No URL provided")
            missing_urls.append(song)
            continue

        print(f"  Full URL: {song['url']}")

        # Create shortened URL
        result = create_short_url(
            original_url=song['url'],
            path=song['shortcode'],
            title=f"Beyond the Swamp - {song['name']}"
        )

        if result['success']:
            print(f"  ✅ Created: {result['short_url']}")
            created.append({
                'chapter': song['chapter'],
                'name': song['name'],
                'shortcode': song['shortcode'],
                'short_url': result['short_url'],
                'full_url': song['url']
            })
        elif 'already exists' in result['message']:
            print(f"  ℹ️  Already exists: {result['short_url']}")
            skipped.append({
                'chapter': song['chapter'],
                'name': song['name'],
                'shortcode': song['shortcode'],
                'short_url': result['short_url'],
                'full_url': song['url']
            })
        else:
            print(f"  ❌ ERROR: {result['message']}")
            errors.append({
                'chapter': song['chapter'],
                'name': song['name'],
                'shortcode': song['shortcode'],
                'error': result['message']
            })

    # Summary
    print("\n" + "="*80)
    print("SUMMARY")
    print("="*80)
    print(f"✅ Created:       {len(created)}")
    print(f"ℹ️  Already exist: {len(skipped)}")
    print(f"⚠️  Missing URLs:  {len(missing_urls)}")
    print(f"❌ Errors:        {len(errors)}")

    if missing_urls:
        print("\n" + "-"*80)
        print("SONGS NEEDING URLs:")
        print("-"*80)
        for song in missing_urls:
            print(f"  Chapter {song['chapter']:2d}: {song['name']} ({song['shortcode']})")

    if errors:
        print("\n" + "-"*80)
        print("ERRORS:")
        print("-"*80)
        for error in errors:
            print(f"  Chapter {error['chapter']:2d}: {error['name']}")
            print(f"    Error: {error['error']}")

    # Write results to file
    output_file = 'BeyondTheSwamp_Shortened_URLs_Created.txt'
    with open(output_file, 'w') as f:
        f.write("Beyond the Swamp - Shortened URLs\n")
        f.write("="*80 + "\n\n")

        f.write("CREATED URLS:\n")
        f.write("-"*80 + "\n")
        for item in created:
            f.write(f"Chapter {item['chapter']:2d}: {item['name']}\n")
            f.write(f"  Shortcode:  {item['shortcode']}\n")
            f.write(f"  Short URL:  {item['short_url']}\n")
            f.write(f"  Full URL:   {item['full_url']}\n\n")

        if skipped:
            f.write("\nALREADY EXISTING URLs:\n")
            f.write("-"*80 + "\n")
            for item in skipped:
                f.write(f"Chapter {item['chapter']:2d}: {item['name']}\n")
                f.write(f"  Shortcode:  {item['shortcode']}\n")
                f.write(f"  Short URL:  {item['short_url']}\n")
                f.write(f"  Full URL:   {item['full_url']}\n\n")

        if missing_urls:
            f.write("\nSONGS NEEDING URLs:\n")
            f.write("-"*80 + "\n")
            for song in missing_urls:
                f.write(f"Chapter {song['chapter']:2d}: {song['name']} ({song['shortcode']})\n")

    print(f"\n✅ Results saved to: {output_file}")
    print("="*80 + "\n")

if __name__ == "__main__":
    main()
