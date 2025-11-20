#!/usr/bin/env python3
"""
LinkedIn Job Auto-Apply Bot
Automatically searches and applies to Full Stack Developer jobs
"""

import os
import time
from datetime import datetime
from playwright.sync_api import sync_playwright

# Configuration
LINKEDIN_EMAIL = os.getenv('LINKEDIN_EMAIL') or input("LinkedIn Email: ")
LINKEDIN_PASSWORD = os.getenv('LINKEDIN_PASSWORD') or input("LinkedIn Password: ")
PHONE = "+972-52-329-6692"
MAX_APPLICATIONS = 5
MIN_MATCH_SCORE = 85

def calculate_match(title, description):
    """Calculate job match score"""
    text = (title + " " + description).lower()
    score = 0
    
    if any(kw in text for kw in ["react", "react.js"]):
        score += 25
    if "typescript" in text or " ts " in text:
        score += 25
    if any(kw in text for kw in ["python", "node", "node.js", "fastapi"]):
        score += 25
    if "tel aviv" in text:
        score += 15
    if not any(kw in text for kw in ["senior", "lead", "principal"]):
        score += 10
    
    return score

def run_bot():
    print("="*70)
    print("🤖 LINKEDIN JOB AUTO-APPLY BOT")
    print("="*70)
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Target: React + TypeScript + Python/Node jobs")
    print(f"Max Applications: {MAX_APPLICATIONS}")
    print("="*70)
    
    applications = 0
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            # Login
            print("\n[1/3] 🔐 Logging into LinkedIn...")
            page.goto("https://www.linkedin.com/login")
            page.fill("input#username", LINKEDIN_EMAIL)
            page.fill("input#password", LINKEDIN_PASSWORD)
            page.click("button[type='submit']")
            page.wait_for_timeout(5000)
            
            if "checkpoint" in page.url:
                print("⚠️  2FA required - please complete manually")
                page.wait_for_timeout(60000)
            
            print("✅ Logged in")
            
            # Search
            print("\n[2/3] 🔍 Searching for jobs...")
            url = (
                "https://www.linkedin.com/jobs/search/"
                "?keywords=Full+Stack+Developer+React+TypeScript"
                "&location=Israel&distance=30&f_E=2,3&f_AL=true"
                "&f_TPR=r604800&geoId=101620260"
            )
            page.goto(url)
            page.wait_for_timeout(3000)
            
            jobs = page.locator("div.job-search-card").all()
            print(f"✅ Found {len(jobs)} Easy Apply jobs")
            
            # Apply
            print(f"\n[3/3] 📝 Applying to jobs (≥{MIN_MATCH_SCORE}%)...")
            
            for i, card in enumerate(jobs[:20]):
                if applications >= MAX_APPLICATIONS:
                    print(f"\n✋ Reached limit ({MAX_APPLICATIONS})")
                    break
                
                try:
                    title = card.locator("h3").inner_text().strip()
                    company = card.locator("h4").inner_text().strip()
                    
                    card.click()
                    page.wait_for_timeout(2000)
                    
                    desc = ""
                    try:
                        desc_elem = page.locator("div.show-more-less-html__markup")
                        if desc_elem.count() > 0:
                            desc = desc_elem.first.inner_text().lower()
                    except:
                        pass
                    
                    score = calculate_match(title, desc)
                    
                    print(f"\n  Job {i+1}: {title}")
                    print(f"  Company: {company}")
                    print(f"  Match: {score}%")
                    
                    if score >= MIN_MATCH_SCORE:
                        print(f"  ✅ APPLYING...")
                        
                        easy_apply = page.locator("button:has-text('Easy Apply')")
                        if easy_apply.count() > 0:
                            easy_apply.first.click()
                            page.wait_for_timeout(2000)
                            
                            # Fill phone
                            phone_input = page.locator("input[type='tel']")
                            if phone_input.count() > 0:
                                phone_input.first.fill(PHONE)
                            
                            # Navigate to submit
                            for _ in range(5):
                                submit_btn = page.locator("button:has-text('Submit application')")
                                if submit_btn.count() > 0:
                                    # Uncheck Follow
                                    follow = page.locator("label:has-text('Follow')")
                                    if follow.count() > 0:
                                        try:
                                            follow.first.click()
                                        except:
                                            pass
                                    
                                    submit_btn.first.click()
                                    page.wait_for_timeout(3000)
                                    print(f"  ✅ SUBMITTED!")
                                    applications += 1
                                    break
                                
                                next_btn = page.locator("button:has-text('Next')")
                                if next_btn.count() > 0:
                                    next_btn.first.click()
                                    page.wait_for_timeout(1500)
                                else:
                                    # Close modal
                                    dismiss = page.locator("button[aria-label='Dismiss']")
                                    if dismiss.count() > 0:
                                        dismiss.first.click()
                                    break
                        else:
                            print(f"  ⚠️  No Easy Apply")
                    else:
                        print(f"  ⏭️  Skipped ({score}% < {MIN_MATCH_SCORE}%)")
                
                except Exception as e:
                    print(f"  ❌ Error: {str(e)[:50]}")
            
            # Summary
            print("\n" + "="*70)
            print("📊 SUMMARY")
            print("="*70)
            print(f"Applications Submitted: {applications}")
            print(f"Time: {datetime.now().strftime('%H:%M:%S')}")
            print("="*70)
            
            print("\nClosing in 10 seconds...")
            page.wait_for_timeout(10000)
            
        except Exception as e:
            print(f"\n❌ Error: {e}")
        finally:
            browser.close()
    
    print("\n✅ Bot finished!")

if __name__ == "__main__":
    run_bot()