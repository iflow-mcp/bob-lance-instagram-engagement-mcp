#!/usr/bin/env python3
# 简单直接地修改源文件以支持测试模式

with open('src/index.ts', 'r') as f:
    content = f.read()

# 替换环境变量验证部分
old_validation = '''const INSTAGRAM_USERNAME = process.env.INSTAGRAM_USERNAME;
const INSTAGRAM_PASSWORD = process.env.INSTAGRAM_PASSWORD;

// Validate required environment variables
if (!INSTAGRAM_USERNAME || !INSTAGRAM_PASSWORD) {
  console.error('[Error] Missing required environment variables: INSTAGRAM_USERNAME and INSTAGRAM_PASSWORD');
  process.exit(1);
}'''

new_validation = '''const INSTAGRAM_USERNAME = process.env.INSTAGRAM_USERNAME;
const INSTAGRAM_PASSWORD = process.env.INSTAGRAM_PASSWORD;
const TEST_MODE = process.env.TEST_MODE === 'true';

// Validate required environment variables (unless in test mode)
if (!TEST_MODE && (!INSTAGRAM_USERNAME || !INSTAGRAM_PASSWORD)) {
  console.error('[Error] Missing required environment variables: INSTAGRAM_USERNAME and INSTAGRAM_PASSWORD');
  process.exit(1);
}'''

content = content.replace(old_validation, new_validation, 1)

# 替换loginToInstagram方法
old_login = '''  private async loginToInstagram(): Promise<boolean> {
    if (this.isLoggedIn) return true;
    
    // Add retry logic or more robust error handling if needed
    try {
      console.error('[Auth] Attempting to log in to Instagram...');
      this.ig.state.generateDevice(INSTAGRAM_USERNAME!);
      // Optional: Add proxy support if needed
      // this.ig.state.proxyUrl = process.env.IG_PROXY; 
      await this.ig.account.login(INSTAGRAM_USERNAME!, INSTAGRAM_PASSWORD!);
      this.isLoggedIn = true;
      console.error('[Auth] Successfully logged in to Instagram');
      return true;
    } catch (error: any) {
      console.error('[Auth Error] Failed to log in to Instagram:', error.message || error);
      // Consider specific error handling (e.g., ChallengeRequiredError)
      return false;
    }
  }'''

new_login = '''  private async loginToInstagram(): Promise<boolean> {
    if (this.isLoggedIn) return true;

    // Skip actual login in test mode
    if (TEST_MODE) {
      console.error('[Auth] Test mode enabled - skipping actual Instagram login');
      this.isLoggedIn = true;
      return true;
    }

    // Add retry logic or more robust error handling if needed
    try {
      console.error('[Auth] Attempting to log in to Instagram...');
      this.ig.state.generateDevice(INSTAGRAM_USERNAME!);
      // Optional: Add proxy support if needed
      // this.ig.state.proxyUrl = process.env.IG_PROXY;
      await this.ig.account.login(INSTAGRAM_USERNAME!, INSTAGRAM_PASSWORD!);
      this.isLoggedIn = true;
      console.error('[Auth] Successfully logged in to Instagram');
      return true;
    } catch (error: any) {
      console.error('[Auth Error] Failed to log in to Instagram:', error.message || error);
      // Consider specific error handling (e.g., ChallengeRequiredError)
      return false;
    }
  }'''

content = content.replace(old_login, new_login, 1)

with open('src/index.ts', 'w') as f:
    f.write(content)

print("✅ Modified successfully")