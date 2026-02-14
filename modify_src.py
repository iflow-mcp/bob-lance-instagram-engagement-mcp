#!/usr/bin/env python3
import sys

# 读取源文件
with open('src/index.ts', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# 找到需要修改的行并替换
new_lines = []
for i, line in enumerate(lines):
    # 替换第25行：环境变量验证
    if i == 24 and line.strip().startswith('const INSTAGRAM_USERNAME'):
        new_lines.append('const INSTAGRAM_USERNAME = process.env.INSTAGRAM_USERNAME;\n')
        new_lines.append('const INSTAGRAM_PASSWORD = process.env.INSTAGRAM_PASSWORD;\n')
        new_lines.append('const TEST_MODE = process.env.TEST_MODE === \'true\';\n')
        new_lines.append('\n')
        new_lines.append('// Validate required environment variables (unless in test mode)\n')
        new_lines.append('if (!TEST_MODE && (!INSTAGRAM_USERNAME || !INSTAGRAM_PASSWORD)) {\n')
        new_lines.append('  console.error(\'[Error] Missing required environment variables: INSTAGRAM_USERNAME and INSTAGRAM_PASSWORD\');\n')
        new_lines.append('  process.exit(1);\n')
        new_lines.append('}\n')
        # 跳过原来的26-30行
        continue
    # 跳过原来的26-30行（已在新代码中包含）
    if 25 <= i < 30:
        continue
    # 替换loginToInstagram方法
    if '  private async loginToInstagram(): Promise<boolean> {' in line:
        new_lines.append('  private async loginToInstagram(): Promise<boolean> {\n')
        new_lines.append('    if (this.isLoggedIn) return true;\n')
        new_lines.append('\n')
        new_lines.append('    // Skip actual login in test mode\n')
        new_lines.append('    if (TEST_MODE) {\n')
        new_lines.append('      console.error(\'[Auth] Test mode enabled - skipping actual Instagram login\');\n')
        new_lines.append('      this.isLoggedIn = true;\n')
        new_lines.append('      return true;\n')
        new_lines.append('    }\n')
        new_lines.append('\n')
        # 添加原来的登录逻辑
        new_lines.append('    // Add retry logic or more robust error handling if needed\n')
        new_lines.append('    try {\n')
        new_lines.append('      console.error(\'[Auth] Attempting to log in to Instagram...\');\n')
        new_lines.append('      this.ig.state.generateDevice(INSTAGRAM_USERNAME!);\n')
        new_lines.append('      // Optional: Add proxy support if needed\n')
        new_lines.append('      // this.ig.state.proxyUrl = process.env.IG_PROXY; \n')
        new_lines.append('      await this.ig.account.login(INSTAGRAM_USERNAME!, INSTAGRAM_PASSWORD!);\n')
        new_lines.append('      this.isLoggedIn = true;\n')
        new_lines.append('      console.error(\'[Auth] Successfully logged in to Instagram\');\n')
        new_lines.append('      return true;\n')
        new_lines.append('    } catch (error: any) {\n')
        new_lines.append('      console.error(\'[Auth Error] Failed to log in to Instagram:\', error.message || error);\n')
        new_lines.append('      // Consider specific error handling (e.g., ChallengeRequiredError)\n')
        new_lines.append('      return false;\n')
        new_lines.append('    }\n')
        # 跳过原来的loginToInstagram方法体
        # 读取直到遇到方法的结束 }
        brace_count = 0
        start_reading = False
        for j in range(i+1, len(lines)):
            if lines[j].strip().startswith('// Add retry logic'):
                # 已经在新代码中添加了，开始跳过
                start_reading = True
                continue
            if start_reading:
                if '{' in lines[j]:
                    brace_count += lines[j].count('{')
                if '}' in lines[j]:
                    brace_count -= lines[j].count('}')
                    if brace_count < 0:  # 方法结束
                        # 跳过这一行和下一行的setupToolHandlers开始
                        new_lines.append(lines[j+1] if j+1 < len(lines) else '')
                        break
        # 跳过原来loginToInstagram的所有行
        continue
    new_lines.append(line)

# 保存修改后的文件
with open('src/index.ts', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("✅ Source file modified successfully for test mode support")